import sys
src=open('/home/user/projects/yidu-read/03_scenes/blockout/blockout.py').read().split("if __name__ == '__main__':")[0]
__file__='/home/user/projects/yidu-read/03_scenes/blockout/blockout.py'
exec(src)
ppl = 'p' in sys.argv[1:]
M['person']=(230,228,235); M['bowl']=(245,245,245); M['phone']=(30,30,32); M['head']=(250,215,190)
# 桌面道具（以 04A 双人镜头为准）：桌 x0.3-1.0, y2.15-2.85, 面高0.77
box(0.78,2.62,0.77,0.96,2.80,0.86,'bowl','顾言面碗')      # 顾言面前的面碗（北半边）
box(0.50,2.65,0.77,0.64,2.79,0.84,'bowl','汤碗')          # 老陈端来的汤，靠墙一侧
box(0.44,2.36,0.77,0.515,2.52,0.785,'phone','手机')        # 手机平放在桌子中间，两人之间
# 凳子
box(0.5,3.05,0,0.8,3.35,0.45,'wood'); box(0.5,1.65,0,0.8,1.95,0.45,'wood')
if ppl:
    # 顾言：桌北侧，面朝南
    box(0.43,3.05,0.45,0.87,3.30,1.05,'person'); box(0.56,3.08,1.05,0.74,3.28,1.32,'head')
    box(0.45,2.80,0.72,0.85,3.05,0.90,'person')   # 小臂搭桌
    # 老陈：桌南侧，面朝北
    box(0.41,1.70,0.45,0.89,1.95,1.05,'person'); box(0.56,1.72,1.05,0.74,1.92,1.30,'head')
    box(0.45,1.95,0.72,0.85,2.20,0.90,'person')
globals()['A']=np.array([b[:6] for b in B],dtype=np.float32); globals()['COL']=np.array([M[b[6]] for b in B],dtype=np.float32)
s='_ppl' if ppl else ''
im=render((1.62,0.90,1.15),(0.58,3.15,1.15),40,Hh=1150,name='S3E_ots_on_guyan'+s); im.crop((0,575-256,1376,575-256+774)).save(os.path.join(OUT,'S3E_ots_on_guyan'+s+'.png'))
im=render((1.62,4.10,1.15),(0.58,1.85,1.15),40,Hh=1150,name='S3F_ots_on_chen'+s); im.crop((0,575-256,1376,575-256+774)).save(os.path.join(OUT,'S3F_ots_on_chen'+s+'.png'))
