"""《已读》老街 + 面馆 + 钟表铺 三维白模（纯 numpy 光线投射，轴对齐盒子）
坐标：x 向东，y 向北，z 向上，单位米。
面馆室内：x 0–6，y 0–5，临街门脸在 y=5（朝北）。
老街：y 5–11（约 6 米宽），钟表铺门脸在 y=11（朝南）。
用法：python3 blockout.py  → 输出 renders/*.png
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import os, math

OUT = os.path.join(os.path.dirname(__file__), 'renders')
os.makedirs(OUT, exist_ok=True)

# 材质颜色（白模用的区分色，不是最终颜色）
M = {
    'wall':    (205, 200, 190),  # 白墙
    'dado':    (70, 120, 90),    # 墨绿墙裙
    'tile':    (225, 228, 228),  # 厨房白瓷砖
    'floor':   (150, 148, 140),  # 水磨石
    'wood':    (140, 100, 65),   # 木桌木凳
    'frame':   (35, 75, 60),     # 墨绿门窗框
    'steel':   (175, 180, 185),  # 不锈钢
    'clock':   (90, 60, 40),     # 摆钟
    'brick':   (150, 85, 65),    # 红砖
    'stone':   (120, 120, 118),  # 青石板
    'shutter': (95, 95, 100),    # 卷闸
    'trunk':   (110, 105, 90),   # 梧桐树干
    'sign':    (160, 140, 110),  # 空白木招牌
    'lamp':    (255, 220, 120),  # 灯
    'grey':    (130, 130, 135),  # 邻居外墙
    'river':   (60, 80, 100),
    'clockface': (235, 230, 210),
}
B = []  # (xmin,ymin,zmin,xmax,ymax,zmax,mat,label)
def box(x0, y0, z0, x1, y1, z1, mat, label=''):
    B.append((min(x0,x1), min(y0,y1), min(z0,z1), max(x0,x1), max(y0,y1), max(z0,z1), mat, label))

H = 3.2  # 面馆层高
# ---------------- 面馆 E03 ----------------
box(-0.3, -0.3, -0.1, 6.3, 5.0, 0.0, 'floor')          # 地面
box(-0.3, -0.3, H, 6.3, 5.3, H+0.2, 'wall')             # 天花
# 西墙（x=0）墙裙 + 白墙
box(-0.3, -0.3, 0, 0, 5.0, 1.1, 'dado'); box(-0.3, -0.3, 1.1, 0, 5.0, H, 'wall')
# 南墙（y=0）
box(-0.3, -0.3, 0, 6.3, 0, 1.1, 'dado'); box(-0.3, -0.3, 1.1, 6.3, 0, H, 'wall')
# 东墙（x=6）厨房瓷砖
box(6.0, -0.3, 0, 6.3, 5.0, 2.2, 'tile'); box(6.0, -0.3, 2.2, 6.3, 5.0, H, 'wall')
# 北墙＝临街门脸（y 5.0–5.25），从西到东：砖柱 | 大窗 | 砖柱 | 窄门 | 墙
FY0, FY1 = 5.0, 5.25
box(-0.3, FY0, 0, 0.4, FY1, H, 'grey', '西柱')
# 大窗 x 0.4–3.4：窗台以下墙裙板，窗台 0.8，窗顶 2.7；两扇大玻璃（中间一根竖框）
box(0.4, FY0, 0, 3.4, FY1, 0.8, 'frame', '窗下板')
box(0.4, FY0, 0.8, 3.4, FY1, 0.88, 'frame'); box(0.4, FY0, 2.62, 3.4, FY1, 2.7, 'frame')
box(0.4, FY0, 0.8, 0.48, FY1, 2.7, 'frame'); box(3.32, FY0, 0.8, 3.4, FY1, 2.7, 'frame')
box(1.86, FY0, 0.8, 1.94, FY1, 2.7, 'frame', '窗中竖框')
box(0.4, FY0, 2.7, 3.4, FY1, H, 'grey')
box(3.4, FY0, 0, 3.95, FY1, H, 'grey', '中柱')
# 窄门 x 3.95–4.85（0.9 宽，高 2.3，上方气窗到 2.7）；门框 + 3 排玻璃格（只画框）
box(3.95, FY0, 0, 4.03, FY1, 2.7, 'frame'); box(4.77, FY0, 0, 4.85, FY1, 2.7, 'frame')
for zz in (0.0, 0.85, 1.55, 2.25, 2.3, 2.62):
    box(3.95, FY0+0.08, zz, 4.85, FY0+0.16, zz+0.07, 'frame')
box(3.95, FY0, 2.7, 4.85, FY1, H, 'grey')
box(4.85, FY0, 0, 6.3, FY1, H, 'grey', '东墙段')
box(4.33, FY0+0.1, 2.35, 4.47, FY0+0.2, 2.6, 'steel', '铜风铃')
# 门脸外立面：二层 + 招牌 + 檐
box(-0.3, FY0, H, 6.3, FY1, 7.0, 'grey')
box(0.6, FY1, 2.85, 3.2, FY1+0.06, 3.15, 'sign', '空白招牌')
box(-0.3, FY1, 3.25, 6.3, FY1+0.5, 3.35, 'frame', '檐')
# 门旁两只矮凳（街上）
box(3.45, 5.4, 0, 3.8, 5.7, 0.42, 'wood'); box(5.0, 5.4, 0, 5.35, 5.7, 0.42, 'wood')
# 靠窗那张桌：垂直于窗，x 1.55–2.25，y 4.0–4.9，高 0.75；两侧长凳
box(1.55, 4.0, 0.72, 2.25, 4.9, 0.77, 'wood', '靠窗桌')
for (lx, ly) in ((1.6,4.05),(2.15,4.05),(1.6,4.8),(2.15,4.8)): box(lx, ly, 0, lx+0.05, ly+0.05, 0.72, 'wood')
box(1.15, 4.0, 0.42, 1.45, 4.9, 0.46, 'wood', '西长凳'); box(1.2, 4.05, 0, 1.4, 4.85, 0.42, 'wood')
box(2.35, 4.0, 0.42, 2.65, 4.9, 0.46, 'wood', '东长凳'); box(2.4, 4.05, 0, 2.6, 4.85, 0.42, 'wood')
# 西墙摆钟 + 下面一张桌
box(0.0, 2.3, 1.7, 0.18, 2.75, 2.5, 'clock', '摆钟'); box(0.18, 2.4, 2.1, 0.19, 2.65, 2.38, 'clockface')
box(0.3, 2.15, 0.72, 1.0, 2.85, 0.77, 'wood', '摆钟下桌')
for (lx, ly) in ((0.35,2.2),(0.9,2.2),(0.35,2.75),(0.9,2.75)): box(lx, ly, 0, lx+0.05, ly+0.05, 0.72, 'wood')
box(1.15, 2.3, 0, 1.45, 2.7, 0.45, 'wood')
# 南墙两张桌
for tx in (1.6, 3.2):
    box(tx, 0.15, 0.72, tx+0.8, 0.8, 0.77, 'wood')
    for (lx, ly) in ((tx+0.05,0.2),(tx+0.7,0.2),(tx+0.05,0.7),(tx+0.7,0.7)): box(lx, ly, 0, lx+0.05, ly+0.05, 0.72, 'wood')
    box(tx+0.2, 1.0, 0, tx+0.6, 1.3, 0.45, 'wood')
# 东侧厨房：靠东墙灶台 + 前面出餐台（L 形，北端给门留 1.2 米通道）
box(5.3, 0.3, 0, 6.0, 3.6, 0.9, 'steel', '灶台')
box(5.4, 1.8, 0.9, 5.95, 2.4, 1.6, 'steel', '大汤锅')
box(5.45, 2.7, 0.9, 5.9, 3.1, 1.25, 'steel', '小锅')
box(4.6, 0.3, 0, 4.9, 3.6, 1.0, 'wood', '出餐台'); box(4.55, 0.3, 1.0, 4.95, 3.6, 1.05, 'wood')
box(5.3, 1.2, 2.3, 6.0, 3.2, 2.7, 'steel', '油烟罩')
box(5.85, 0.4, 1.8, 6.0, 1.4, 1.84, 'wood', '碗搁板')
# 吊灯
for (lx, ly) in ((1.9, 4.45), (1.9, 1.5), (3.6, 2.5), (5.0, 2.0)):
    box(lx-0.01, ly-0.01, 2.5, lx+0.01, ly+0.01, H, 'steel'); box(lx-0.17, ly-0.17, 2.38, lx+0.17, ly+0.17, 2.5, 'lamp')

# ---------------- 老街 E06 ----------------
box(-40, 5.25, -0.1, 45, 11.0, 0.0, 'stone', '青石板路')
box(-40, 5.25, 0, 45, 5.6, 0.12, 'stone', '面馆台阶'); box(-40, 10.7, 0, 45, 11.0, 0.12, 'stone')
# 南侧邻居（面馆东西两边）
box(-40, FY0, 0, -0.3, FY1+0.05, 7.0, 'grey'); box(6.3, FY0, 0, 45, FY1+0.05, 7.0, 'grey')
for sx in range(-36, -1, 5): box(sx, FY1+0.05, 0, sx+3.2, FY1+0.1, 2.6, 'shutter')
for sx in range(8, 40, 5): box(sx, FY1+0.05, 0, sx+3.2, FY1+0.1, 2.6, 'shutter')
box(-40, FY1, 3.25, 45, FY1+0.5, 3.35, 'frame')
# 北侧：钟表铺 x 1.5–4.5 门脸（全敞开），进深 5 米；两层红砖
CY = 11.0
box(-40, CY, 0, 1.5, CY+0.25, 7.0, 'grey'); box(4.5, CY, 0, 45, CY+0.25, 7.0, 'grey')
box(1.3, CY, 0, 1.5, CY+0.25, 7.0, 'brick'); box(4.5, CY, 0, 4.7, CY+0.25, 7.0, 'brick')
box(1.5, CY, 2.8, 4.5, CY+0.25, 7.0, 'brick', '钟表铺二层')
box(1.5, CY-0.05, 2.6, 4.5, CY+0.2, 2.8, 'shutter', '收起的卷闸')
for sx in range(-36, -3, 5): box(sx, CY-0.05, 0, sx+3.2, CY, 2.6, 'shutter')
for sx in range(7, 40, 5): box(sx, CY-0.05, 0, sx+3.2, CY, 2.6, 'shutter')
box(-40, CY-0.5, 3.25, 45, CY, 3.35, 'frame')
# 钟表铺室内
box(1.5, CY, -0.05, 4.5, CY+5, 0.0, 'wood'); box(1.5, CY, 3.0, 4.5, CY+5, 3.1, 'wall')
box(1.5, CY+4.8, 0, 4.5, CY+5.0, 3.0, 'clock', '钟墙'); 
for i in range(6):
    for j in range(3): box(1.75+i*0.45, CY+4.78, 1.0+j*0.6, 2.05+i*0.45, CY+4.8, 1.3+j*0.6, 'clockface')
box(1.3, CY, 0, 1.5, CY+5, 3.0, 'wood', '西搁架'); box(4.5, CY, 0, 4.7, CY+5, 3.0, 'wood', '东搁架')
box(1.9, CY+0.4, 0.75, 4.1, CY+1.1, 0.8, 'wood', '工作台')
box(2.0, CY+0.45, 0, 4.0, CY+1.05, 0.75, 'wood')
box(2.0, CY+0.5, 0.8, 2.15, CY+0.65, 1.25, 'lamp', '台灯')
# 门楣铁架挂钟招牌
box(1.6, CY-0.9, 3.1, 1.66, CY, 3.16, 'frame'); box(1.45, CY-0.75, 2.55, 1.8, CY-0.68, 3.05, 'clockface', '挂钟招牌')
# 梧桐：钟表铺门前偏西、面馆门前偏东
box(0.3, 9.9, 0, 0.75, 10.35, 6.5, 'trunk', '梧桐1'); box(6.2, 5.8, 0, 6.65, 6.25, 6.5, 'trunk', '梧桐2')
# 东头江边：石栏 + 江面
box(40, 5.25, 0, 40.6, 11, 1.0, 'stone', '江边石栏'); box(40.6, -20, -0.5, 200, 40, -0.4, 'river')

A = np.array([b[:6] for b in B], dtype=np.float32)
MAT = [b[6] for b in B]
COL = np.array([M[m] for m in MAT], dtype=np.float32)
SKY = np.array([150, 165, 185], np.float32)

def render(cam, target, fov_h_deg, W=1376, Hh=768, name='r', ortho=None):
    cam = np.array(cam, np.float32); target = np.array(target, np.float32)
    f = target - cam; f /= np.linalg.norm(f)
    up = np.array([0, 0, 1], np.float32)
    if abs(f @ up) > 0.99: up = np.array([0, 1, 0], np.float32)
    r = np.cross(f, up); r /= np.linalg.norm(r); u = np.cross(r, f)
    xs = (np.arange(W) + 0.5) / W * 2 - 1; ys = 1 - (np.arange(Hh) + 0.5) / Hh * 2
    X, Y = np.meshgrid(xs, ys)
    if ortho:
        O = cam + X[..., None] * r * ortho + Y[..., None] * u * ortho * Hh / W
        D = np.broadcast_to(f, O.shape)
    else:
        th = math.tan(math.radians(fov_h_deg) / 2)
        D = f + X[..., None] * r * th + Y[..., None] * u * th * Hh / W
        D = D / np.linalg.norm(D, axis=-1, keepdims=True)
        O = np.broadcast_to(cam, D.shape)
    O = O.reshape(-1, 3).astype(np.float32); D = D.reshape(-1, 3).astype(np.float32)
    N = O.shape[0]
    tbest = np.full(N, np.inf, np.float32); ibest = np.full(N, -1, np.int32); nax = np.zeros(N, np.int8)
    CH = 60000
    for s in range(0, N, CH):
        o = O[s:s+CH]; d = D[s:s+CH]
        inv = 1.0 / np.where(np.abs(d) < 1e-9, 1e-9, d)
        tb = np.full(len(o), np.inf, np.float32); ib = np.full(len(o), -1, np.int32); ab = np.zeros(len(o), np.int8)
        for k in range(len(A)):
            t0 = (A[k, :3] - o) * inv; t1 = (A[k, 3:] - o) * inv
            tmin3 = np.minimum(t0, t1); tmax3 = np.maximum(t0, t1)
            tn = tmin3.max(1); tf = tmax3.min(1)
            tn0 = np.maximum(tn, 0.0)
            hit = (tf >= np.maximum(tn0, 1e-4)) & (tn0 < tb)
            if hit.any():
                tb[hit] = tn0[hit]; ib[hit] = k; ab[hit] = tmin3[hit].argmax(1)
        tbest[s:s+CH] = tb; ibest[s:s+CH] = ib; nax[s:s+CH] = ab
    img = np.tile(SKY, (N, 1))
    m = ibest >= 0
    nrm = np.zeros((N, 3), np.float32); nrm[np.arange(N), nax] = 1
    nrm[m] *= -np.sign(D[m][np.arange(m.sum()), nax[m]])[:, None]
    L = np.array([0.35, -0.5, 0.8], np.float32); L /= np.linalg.norm(L)
    lam = np.clip(nrm @ L, 0, 1) * 0.45 + 0.6
    c = COL[ibest[m]] * lam[m, None]
    if not ortho:
        fog = np.clip(tbest[m] / 70.0, 0, 0.6)[:, None]
        c = c * (1 - fog) + SKY * fog
    img[m] = c
    img = img.reshape(Hh, W, 3)
    # 描边：物体编号或法线变化处画深色线，便于 AI 读结构
    idm = ibest.reshape(Hh, W); ax = nax.reshape(Hh, W)
    e = np.zeros((Hh, W), bool)
    e[:, 1:] |= (idm[:, 1:] != idm[:, :-1]) | (ax[:, 1:] != ax[:, :-1])
    e[1:, :] |= (idm[1:, :] != idm[:-1, :]) | (ax[1:, :] != ax[:-1, :])
    img[e] *= 0.45
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    im.save(os.path.join(OUT, name + '.png'))
    return im

# 机位库（每个镜头只能从这里选机位）
SETUPS = {
    # 名称: (机位, 看向, 水平视角, 说明)
    'S1_noodle_north':  ((2.6, 0.9, 1.35), (2.4, 5.0, 1.3), 70, '面馆内朝北：靠窗桌、大窗、窄门，窗外是钟表铺'),
    'S2_noodle_east':   ((1.2, 2.3, 1.35), (6.0, 2.6, 1.2), 70, '面馆内朝东：出餐台、灶台、汤锅'),
    'S3_noodle_west':   ((4.3, 2.4, 1.35), (0.0, 2.6, 1.4), 70, '面馆内朝西：摆钟墙，右边是大窗内侧'),
    'S4_street_east':   ((-5.0, 8.6, 1.15), (10.0, 7.6, 1.7), 55, '老街朝东：左钟表铺，右面馆，街尽头是江'),
    'S5_clock_to_south':((3.0, 15.0, 1.3), (2.6, 4.0, 1.4), 60, '钟表铺内朝南：工作台、门脸，对面是面馆'),
    'S6_window_outside':((-1.2, 6.1, 1.4), (5.5, 4.6, 1.2), 50, '面馆大窗外沿门脸朝东斜拍：近处大窗，远处窄门'),
}
if __name__ == '__main__':
    import sys
    only = sys.argv[1:] or list(SETUPS)
    for k in only:
        if k == 'plan':
            render((3.0, 8.0, 2.4), (3.0, 8.0, 0.0), 0, W=1200, Hh=1200, name='plan_topdown', ortho=9.0)
            continue
        c, t, fov, _ = SETUPS[k]
        render(c, t, fov, name=k)
        print('done', k)
