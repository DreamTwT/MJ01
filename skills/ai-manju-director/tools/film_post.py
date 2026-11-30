"""胶片/剧照质感后期：按参考图逐通道直方图匹配（等于从参考图反推一张LUT）＋轻柔化＋辉光＋颗粒。
用法: python3 film_post.py 参考图 图1 图2 ...   代码里调用: apply(im, ref, soft, bloom, grain, strength)，已经很亮的图 strength 用 0.7"""
import sys, numpy as np
from PIL import Image, ImageFilter
def match_lut(ref):
    r=np.asarray(ref.convert('RGB')); luts=[]
    for c in range(3):
        h=np.bincount(r[...,c].ravel(),minlength=256).astype(float); cdf=np.cumsum(h)/h.sum(); luts.append(cdf)
    return luts
def apply(src, ref, soft=0.5, bloom=0.22, grain=5, strength=1.0):
    im=src.convert('RGB'); a=np.asarray(im)
    out=np.empty_like(a); luts=match_lut(ref)
    for c in range(3):
        h=np.bincount(a[...,c].ravel(),minlength=256).astype(float); cdf=np.cumsum(h)/h.sum()
        lut=np.interp(cdf, luts[c], np.arange(256))
        mapped=lut[a[...,c]]; out[...,c]=np.clip(a[...,c]*(1-strength)+mapped*strength,0,255)
    im=Image.fromarray(out.astype(np.uint8))
    W,H=im.size
    if soft: im=im.resize((int(W*soft),int(H*soft)),Image.BILINEAR).resize((W,H),Image.BICUBIC).filter(ImageFilter.GaussianBlur(0.6))
    f=np.asarray(im).astype(float)
    if bloom:
        L=f.mean(2); hi=np.clip((L-170)/60,0,1)[...,None]*f
        b=np.asarray(Image.fromarray(hi.astype(np.uint8)).filter(ImageFilter.GaussianBlur(W/90))).astype(float)
        f=255-(255-f)*(255-b*bloom)/255
    if grain:
        n=np.random.default_rng(1).normal(0,grain,f.shape[:2])[...,None]; f=f+n
    return Image.fromarray(np.clip(f,0,255).astype(np.uint8))
if __name__=='__main__':
    ref=Image.open(sys.argv[1])
    for p in sys.argv[2:]:
        apply(Image.open(p),ref).save(p.rsplit('.',1)[0]+'_post.jpg',quality=92)
