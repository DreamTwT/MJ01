"""画面质感量化（对照参考图用）
暗部 = 亮度第5百分位（越高越灰/越有雾；婚纱剧照≈24，国漫CG≈11）
中值 = 亮度中位数（整体明暗）
锐度 = 3x3中值去噪后的横向梯度均值×1000/宽度（越低越柔；去噪是为了不被颗粒骗）
高光RGB = 亮度>170 区域的平均色（看高光偏冷还是偏暖）
用法: python3 look_measure.py 参考图 图1 图2 ..."""
import sys, numpy as np
from PIL import Image, ImageFilter
for p in sys.argv[1:]:
    im=Image.open(p).convert('RGB'); f=np.asarray(im).astype(float); L=f.mean(2)
    g=np.asarray(im.convert('L').filter(ImageFilter.MedianFilter(3))).astype(float)
    sharp=np.abs(np.diff(g,axis=1)).mean()*1000/im.width
    hi=f[L>170].mean(0).round().astype(int).tolist() if (L>170).any() else None
    print(f'{p:40s} 暗部{np.percentile(L,5):5.0f}  中值{np.percentile(L,50):5.0f}  锐度{sharp:5.2f}  高光RGB{hi}')
