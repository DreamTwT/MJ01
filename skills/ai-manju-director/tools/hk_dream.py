#!/usr/bin/env python3
"""港风梦幻后期：暖色雾型泛光（v1.9）

做四件事：
1. 高光柔和外溢（模拟 1/8～1/4 Black Pro-Mist 黑柔滤镜）
2. 高光边缘的红橙色胶片光晕（halation，柯达 500T 的特征）
3. 暗部被暖绿色薄雾托起（不是死黑），整体降低微对比
4. 港风分离色调：暗部偏墨绿、高光偏琥珀；加细颗粒

用法：
    python3 hk_dream.py 输入.jpg [--bloom 0.6] [--halation 0.35] [--mist 0.12] [--grain 0.04] [-o 输出.jpg]
视频：先用 ffmpeg 拆帧，逐帧处理后再合成；更省事的做法是在剪映／达芬奇里按 references/15 §2.7 的参数手动调。
依赖：pip install pillow numpy
"""
import argparse, os
import numpy as np
from PIL import Image, ImageFilter


def blur(arr, r):
    im = Image.fromarray(np.clip(arr * 255, 0, 255).astype(np.uint8))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255


def process(img, bloom=0.6, halation=0.35, mist=0.12, grain=0.04, seed=0):
    x = np.asarray(img.convert('RGB')).astype(np.float32) / 255
    h, w, _ = x.shape
    s = max(h, w) / 1500  # 按分辨率缩放模糊半径
    lum = x @ np.array([0.299, 0.587, 0.114], np.float32)

    # 1) 高光外溢：只取亮部，两档半径叠加，用 screen 混合
    hi = np.clip((lum - 0.45) / 0.55, 0, 1)[..., None] * x
    b = 0.6 * blur(hi, 18 * s) + 0.4 * blur(hi, 60 * s)
    x = 1 - (1 - x) * (1 - bloom * b)

    # 2) 红橙光晕：更亮的部分，模糊后染成红橙色，只叠在边缘
    hot = np.clip((lum - 0.7) / 0.3, 0, 1)
    ha = blur(np.repeat(hot[..., None], 3, 2), 10 * s)[..., 0] - hot * 0.6
    ha = np.clip(ha, 0, 1)[..., None] * np.array([1.0, 0.35, 0.12], np.float32)
    x = 1 - (1 - x) * (1 - halation * ha)

    # 3) 暖绿薄雾托起暗部 + 降低微对比
    fog = np.array([0.16, 0.19, 0.15], np.float32)  # 深灰绿
    x = fog * mist * 1.5 + x * (1 - fog * mist * 1.5)  # 抬黑位：暗部被薄雾托起，亮部几乎不动
    soft = blur(x, 1.2 * s)
    x = x * 0.8 + soft * 0.2

    # 4) 分离色调：暗部墨绿，高光琥珀
    l2 = (x @ np.array([0.299, 0.587, 0.114], np.float32))[..., None]
    shadow_tint = np.array([-0.02, 0.015, -0.005], np.float32)
    high_tint = np.array([0.03, 0.012, -0.03], np.float32)
    x = x + shadow_tint * (1 - l2) + high_tint * l2

    # 颗粒
    rng = np.random.default_rng(seed)
    g = rng.normal(0, 1, (h, w, 1)).astype(np.float32)
    g = blur(np.repeat(g * 0.5 + 0.5, 3, 2), 0.6 * s) - 0.5
    x = x + g * grain * 2
    return Image.fromarray(np.clip(x * 255, 0, 255).astype(np.uint8))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('inp')
    ap.add_argument('--bloom', type=float, default=0.6)
    ap.add_argument('--halation', type=float, default=0.35)
    ap.add_argument('--mist', type=float, default=0.12)
    ap.add_argument('--grain', type=float, default=0.04)
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    out = a.out or os.path.splitext(a.inp)[0] + '_hkdream.jpg'
    process(Image.open(a.inp), a.bloom, a.halation, a.mist, a.grain).save(out, quality=92)
    print(out)
