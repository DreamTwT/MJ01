from PIL import Image, ImageFilter, ImageOps

SRC = 'E01_reverse_south_v15.jpg'   # 2672x1488 原生2K
OUT = 'E01_reverse_south_v18.jpg'

im = Image.open(SRC).convert('RGB')
W, H = im.size

def soft_paste(base, content, xy, feather=2):
    w, h = content.size
    mask = Image.new('L', (w, h), 255)
    if feather > 0:
        mask = mask.filter(ImageFilter.GaussianBlur(feather))
    base.paste(content, xy, mask)

# ===== 0) 鞋柜左移30px，让出正门左门套 =====
# 鞋柜原占 [1145,1235]，左移 -> [1115,1205]；原位置右段 [1205,1240] 需要还原成 墙/门套/地板
cab = im.crop((1140, 690, 1240, 1130))
soft_paste(im, cab, (1110, 690), feather=2)
# 墙面部分 [1205,1220]x[690,1090] <- 两门之间墙面
soft_paste(im, im.crop((1600, 690, 1615, 1090)), (1205, 690), feather=2)
# 门套还原 [1220,1240]x[690,1090] <- 右门套无合页段 [1560,800,1580,1000] 纵向拉伸（门套线条是竖向，纵向拉伸无痕）
casing = im.crop((1560, 800, 1580, 1000)).resize((20, 400), Image.LANCZOS)
soft_paste(im, casing, (1220, 690), feather=2)
# 地板部分 [1205,1240]x[1090,1130] <- 两门之间地板
soft_paste(im, im.crop((1600, 1090, 1635, 1130)), (1205, 1090), feather=2)

# ===== 1) 纵向 1488 -> 1604：顶部镜像60px，底部76px拉成132px =====
TOP = 60
top_ext = im.crop((0, 0, W, TOP)).transpose(Image.FLIP_TOP_BOTTOM)
bot_ext = im.crop((0, H - 76, W, H)).resize((W, 132), Image.LANCZOS)
canvas = Image.new('RGB', (W, TOP + 1412 + 132))          # 1604
canvas.paste(top_ext, (0, 0))
canvas.paste(im.crop((0, 0, W, 1412)), (0, TOP))
canvas.paste(bot_ext, (0, TOP + 1412))

# ===== 2) 横向插墙：门原样，房间变宽 =====
# 裁切线（基于上一步画布坐标）：A=1205（鞋柜右缘与门套之间），B=1610（门套与卫生间门之间）
wall_src = canvas.crop((1592, 0, 1652, 1604))              # 两门之间干净墙面 60px 全高
LEFT  = canvas.crop((0, 0, 1205, 1604))
MIDA  = canvas.crop((1205, 0, 1610, 1604))                 # 含完整正门（像素原样）
RIGHT = canvas.crop((1610, 0, W, 1604))                    # 卫生间门+床+画架
INS_A, INS_B = 60, 110

newW = 1205 + INS_A + MIDA.size[0] + INS_B + RIGHT.size[0]  # 2842
out = Image.new('RGB', (newW, 1604))
x = 0
out.paste(LEFT, (x, 0)); x += LEFT.size[0]
out.paste(wall_src, (x, 0)); x += INS_A                    # 60px 原宽
out.paste(MIDA, (x, 0)); x += MIDA.size[0]
out.paste(wall_src.resize((INS_B, 1604), Image.LANCZOS), (x, 0)); x += INS_B
out.paste(RIGHT, (x, 0)); x += RIGHT.size[0]

# ===== 3) 裁成精确 16:9：2842 x 1598（底部裁6px，裁的是拉伸地板） =====
out = out.crop((0, 0, newW, 1598))
out.save(OUT, quality=95)
print('saved', OUT, out.size)
print('正门最终位置: x[%d,%d]，宽度不变360px' % (1205 + INS_A + (1220 - 1205), 1205 + INS_A + (1580 - 1205)))
