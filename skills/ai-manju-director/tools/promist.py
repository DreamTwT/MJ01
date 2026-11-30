"""后期模拟黑柔/雾镜：高光扩散（bloom）＋全局薄雾（mist，抬黑位、降对比）＋微对比柔化。"""
import sys, numpy as np
from PIL import Image, ImageFilter
def blur(f, r): return np.asarray(Image.fromarray(np.clip(f,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(float)
def promist(im, bloom=0.5, mist=0.18, thr=150, soft=0.8, tint=(0.92,1.0,1.04)):
    f=np.asarray(im.convert('RGB')).astype(float); W=f.shape[1]
    if soft: f=blur(f, soft*W/1000)
    L=f.mean(2,keepdims=True); w=np.clip((L-thr)/(255-thr),0,1)**1.5
    g=0.6*blur(f*w, W/120)+0.4*blur(f*w, W/40)          # 两级扩散：近处光晕＋远处泛光
    g=g*np.array(tint)                                     # 冷色泛光
    f=255-(255-f)*(255-g*bloom)/255                        # screen 叠加
    m=blur(f, W/25); f=f*(1-mist)+m*mist                   # 全局薄雾：抬暗部、压对比
    return Image.fromarray(np.clip(f,0,255).astype(np.uint8))
if __name__=='__main__':
    src=Image.open(sys.argv[1]); 
    for name,kw in [('weak',dict(bloom=0.35,mist=0.12)),('mid',dict(bloom=0.6,mist=0.2)),('strong',dict(bloom=0.9,mist=0.3))]:
        promist(src,**kw).save(sys.argv[2]+f'_{name}.jpg',quality=92)
