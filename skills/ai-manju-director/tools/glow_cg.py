"""国漫CG风轻后期：只让亮部柔和外溢+整体略柔，不抬黑位
用法: python3 glow_cg.py in.png [--bloom 0.35 --soft 0.35]  -> in_cgglow.jpg"""
import sys,argparse,os
import numpy as np
from PIL import Image,ImageFilter
ap=argparse.ArgumentParser();ap.add_argument('src',nargs='+')
ap.add_argument('--bloom',type=float,default=0.35);ap.add_argument('--soft',type=float,default=0.35)
ap.add_argument('--thr',type=float,default=140)
a=ap.parse_args()
def blur(f,r):return np.asarray(Image.fromarray(np.clip(f,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(float)
for p in a.src:
    im=Image.open(p).convert('RGB');f=np.asarray(im).astype(float);w=im.width
    L=f.mean(2,keepdims=True)
    hi=f*np.clip((L-a.thr)/(255-a.thr),0,1)          # 只取亮部
    g=0.6*blur(hi,w*0.006)+0.4*blur(hi,w*0.02)        # 两级辉光
    out=255-(255-f)*(255-g*a.bloom)/255               # 滤色叠加，黑位不动
    out=(1-a.soft)*out+a.soft*blur(out,w*0.0025)      # 轻柔焦
    o=os.path.splitext(p)[0]+'_cgglow.jpg';Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save(o,quality=92);print(o)
