"""一键泛光后期：轻黑柔(promist) -> 按参考图调色/抬暗部(film_post) -> 颗粒
用法: python3 glow_pipeline.py 参考图 输入图... [--bloom 0.35 --mist 0.1 --strength 0.85]
输出: 输入名_glow.jpg"""
import sys, argparse, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
import promist as pm, film_post as fp
ap=argparse.ArgumentParser(); ap.add_argument('ref'); ap.add_argument('src',nargs='+')
ap.add_argument('--bloom',type=float,default=0.35); ap.add_argument('--mist',type=float,default=0.10)
ap.add_argument('--strength',type=float,default=0.85); ap.add_argument('--soft',type=float,default=0.6)
ap.add_argument('--grain',type=float,default=2)
a=ap.parse_args(); ref=Image.open(a.ref)
for p in a.src:
    im=pm.promist(Image.open(p).convert('RGB'),bloom=a.bloom,mist=a.mist)
    out=fp.apply(im,ref,soft=a.soft,bloom=0,grain=a.grain,strength=a.strength)
    o=os.path.splitext(p)[0]+'_glow.jpg'; out.save(o,quality=92); print(o)
