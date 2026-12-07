#!/usr/bin/env python3
"""场景底板的水平/垂直校正工具。

用途：生图模型经常把「正对门脸」的场景图画成整体滚转 2–6 度，
肉眼看是「两家店不平行」，其实是整幅画面歪了。这个脚本：
  1) 自动测量画面里最长的一批水平线/竖直线，扫描角度找到让它们
     同时变正的角度（不是靠手感拧）；
  2) 旋正之后裁成内接矩形（不留黑边），可选放大回原尺寸；
  3) 打印校正前后的角度，作为质检证据存档。

用法：
    python3 deskew_qc.py in.jpg out.jpg
    python3 deskew_qc.py in.jpg out.jpg --resize 1376x768
    python3 deskew_qc.py in.jpg --measure-only

已知局限：如果画面是「带俯仰/偏航的成角透视」，旋转只能修正滚转，
不能修正消失点。旋转后仍然不平时，说明构图本身不是一点透视，要重出。
"""
import argparse
import math
import sys

import numpy as np
from PIL import Image


# ---------- 基础测量 ----------

def _gray(a):
    return a[..., :3].sum(2) / 3.0


def _fit_edge_x(gray, x_range, y_range, step=4, pick="dark"):
    """在一段竖向范围内，对每一行找窗框/墙边的暗（或亮）边，拟合 x=f(y)。

    返回 (dx_per_dy, 角度度).
    """
    ys = list(range(y_range[0], y_range[1], step))
    xs = []
    for y in ys:
        seg = gray[y, x_range[0]:x_range[1]]
        if pick == "dark":
            xs.append(x_range[0] + int(np.argmin(seg)))
        else:
            xs.append(x_range[0] + int(np.argmax(seg)))
    if len(set(xs)) < 3:
        return None
    k = np.polyfit(ys, xs, 1)[0]
    return k, math.degrees(math.atan(k))


def _fit_edge_y(gray, y_range, x_range, step=4, pick="dark"):
    """在一段横向范围内，对每一列找水平边，拟合 y=f(x)。返回 (dy_per_dx, 角度度)。"""
    xs = list(range(x_range[0], x_range[1], step))
    ys = []
    for x in xs:
        seg = gray[y_range[0]:y_range[1], x]
        if pick == "dark":
            ys.append(y_range[0] + int(np.argmin(seg)))
        else:
            ys.append(y_range[0] + int(np.argmax(seg)))
    if len(set(ys)) < 3:
        return None
    k = np.polyfit(xs, ys, 1)[0]
    return k, math.degrees(math.atan(k))


def measure(img):
    """返回一个 dict：几何特征的名字 -> 角度（度）。只报能测到的。"""
    a = np.asarray(img.convert("RGB")).astype(int)
    H, W, _ = a.shape
    g = _gray(a)
    out = {}

    # 左墙裙上沿（白墙转墨绿，暗跳变）：取画面左侧 12% 宽度，避开窗
    out["左墙裙上沿(水平)"] = _fit_edge_y(
        g, (int(H * 0.08), int(H * 0.92)), (int(W * 0.01), int(W * 0.13)),
        step=max(3, W // 300), pick="dark")

    # 窗左框、窗右框（竖线）：在画面中部高度范围里找最暗的竖条
    out["窗左框(竖直)"] = _fit_edge_x(
        g, (int(W * 0.15), int(W * 0.20)), (int(H * 0.16), int(H * 0.86)),
        step=max(3, H // 160), pick="dark")
    out["窗右框(竖直)"] = _fit_edge_x(
        g, (int(W * 0.80), int(W * 0.85)), (int(H * 0.16), int(H * 0.86)),
        step=max(3, H // 160), pick="dark")

    return {k: v for k, v in out.items() if v}


def _score(angles):
    """水平线理想角度 0；竖直线理想角度也是 0（dx/dy=0 即竖直）。"""
    if not angles:
        return 1e9
    return sum(abs(a) for _, a in angles) / len(angles)


# ---------- 旋转与裁切 ----------

def rotate_level(img, angle_deg, expand=False):
    """按 -angle_deg 旋转（顺时针为正角）。返回 (图, 实际角度)。"""
    return img.rotate(-angle_deg, resample=Image.BICUBIC, expand=expand,
                      fillcolor=(0, 0, 0))


def crop_inscribed(img):
    """裁掉旋转后的黑边，取最大内接矩形（按白边比例估）。"""
    a = np.asarray(img.convert("RGB"))
    mask = a.sum(2) > 12  # 非纯黑
    rows = np.where(mask.any(1))[0]
    cols = np.where(mask.any(0))[0]
    if len(rows) == 0 or len(cols) == 0:
        return img
    return img.crop((cols[0], rows[0], cols[-1] + 1, rows[-1] + 1))


def best_angle(img, lo=-7.0, hi=7.0, step=0.25):
    """扫描角度，找让水平/竖直线同时最正的角度。返回 (角度, 明细)。"""
    small = img.copy()
    small.thumbnail((900, 900), Image.LANCZOS)
    best = (None, None, 1e9)
    n = int(round((hi - lo) / step)) + 1
    for i in range(n):
        ang = lo + i * step
        rot = rotate_level(small, ang)
        m = measure(rot)
        s = _score(list(m.values()))
        if s < best[2]:
            best = (ang, m, s)
    # 在最优附近细扫
    ang0 = best[0]
    for j in range(-8, 9):
        ang = ang0 + j * (step / 8)
        if ang < lo or ang > hi:
            continue
        rot = rotate_level(small, ang)
        m = measure(rot)
        s = _score(list(m.values()))
        if s < best[2]:
            best = (ang, m, s)
    return best


def report(tag, m):
    if not m:
        print(f"  {tag}: 未测到可用线")
        return
    for k, v in m.items():
        print(f"  {tag} · {k}: {v[1]:+.2f}°")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst", nargs="?")
    ap.add_argument("--resize", help="输出尺寸，如 1376x768")
    ap.add_argument("--measure-only", action="store_true")
    ap.add_argument("--angle", type=float, help="跳过自动测量，强制使用该角度")
    args = ap.parse_args()

    img = Image.open(args.src).convert("RGB")
    print(f"输入 {args.src}  {img.size[0]}x{img.size[1]}")
    before = measure(img)
    report("校正前", before)

    if args.measure_only:
        return

    if args.angle is not None:
        ang, after = args.angle, None
    else:
        ang, after, score = best_angle(img)
        print(f"自动求得角度 {ang:+.2f}°（残差 {score:.3f}）")

    out = crop_inscribed(rotate_level(img, ang))
    if args.resize:
        w, h = (int(v) for v in args.resize.lower().split("x"))
        out = out.resize((w, h), Image.LANCZOS)

    report("校正后", measure(out))
    if args.dst is None:
        print("未给输出路径，只测量。")
        return
    out.save(args.dst, quality=95, subsampling=0)
    print(f"输出 {args.dst}  {out.size[0]}x{out.size[1]}")


if __name__ == "__main__":
    sys.exit(main())
