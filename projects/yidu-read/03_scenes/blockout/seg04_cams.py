"""SEG04 面馆三机位（v3）：A 双人中景、E 过老陈肩拍顾言、F 过顾言肩拍老陈。
桌上道具与人物位置只此一份。用法：python3 seg04_cams.py [p]  （p = 画人物占位）"""
import sys, os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'blockout.py')).read().split("if __name__ == '__main__':")[0]
__file__=os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])),'blockout.py')
exec(src)
ppl='p' in sys.argv[1:]
# 去掉原来摆钟下桌子东侧那只凳子（老陈从桌子南侧拉凳子坐）
B[:]=[b for b in B if not (b[0]==1.15 and b[1]==2.3)]
M['person']=(230,228,235); M['bowl']=(245,245,245); M['phone']=(30,30,32); M['head']=(250,215,190)
# 桌 x0.3-1.0, y2.15-2.85, 面高0.77；顾言坐北，老陈坐南
box(0.56,2.62,0.77,0.74,2.80,0.86,'bowl','面碗：顾言正前方')
box(0.62,2.36,0.77,0.695,2.52,0.785,'phone','手机：桌子中间、面碗前面，长边南北向')
box(0.50,3.05,0,0.80,3.35,0.45,'wood','顾言的凳子')
box(0.50,1.80,0,0.80,2.10,0.45,'wood','老陈的凳子（南侧，半塞在桌下）')
if ppl:
    box(0.43,3.05,0.45,0.87,3.30,1.05,'person'); box(0.56,3.08,1.05,0.74,3.28,1.32,'head')  # 顾言坐
    box(0.45,2.80,0.72,0.85,3.05,0.90,'person')
A_=None
def sync():
    globals()['A']=np.array([b[:6] for b in B],dtype=np.float32); globals()['COL']=np.array([M[b[6]] for b in B],dtype=np.float32)
s='_ppl' if ppl else ''
# A：双人中景（老陈站着端汤，在桌子南边偏东）
if ppl:
    box(1.00,1.55,0,1.40,1.85,1.35,'person'); box(1.12,1.60,1.35,1.30,1.80,1.62,'head')
sync()
im=render((4.30,2.50,1.30),(0.0,2.50,1.30),66,Hh=1150,name='SEG04_A'+s); im.crop((0,176,1376,176+774)).save(os.path.join(OUT,'SEG04_A'+s+'.png'))
# E/F：老陈坐下
if ppl:
    B[:]=[b for b in B if not (b[0]==1.00 and b[1]==1.55) and not (b[0]==1.12 and b[1]==1.60)]
    box(0.41,1.70,0.45,0.89,1.95,1.05,'person'); box(0.56,1.72,1.05,0.74,1.92,1.30,'head')
    box(0.45,1.95,0.72,0.85,2.20,0.90,'person')
# 汤碗（老陈放下后）：面碗靠墙一侧
box(0.33,2.64,0.77,0.47,2.78,0.84,'bowl','汤碗')
sync()
im=render((1.62,0.90,1.15),(0.58,3.15,1.15),40,Hh=1150,name='SEG04_E'+s); im.crop((0,575-256,1376,575-256+774)).save(os.path.join(OUT,'SEG04_E'+s+'.png'))
im=render((1.62,4.10,1.15),(0.58,1.85,1.15),40,Hh=1150,name='SEG04_F'+s); im.crop((0,575-256,1376,575-256+774)).save(os.path.join(OUT,'SEG04_F'+s+'.png'))
