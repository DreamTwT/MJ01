from PIL import Image, ImageFilter

SRC = 'E01_reverse_south_v15.jpg'   # 2672x1488，Seedream 出的干净底图
OUT = 'E01_reverse_south_v17.jpg'

im = Image.open(SRC).convert('RGB')

# ---- 全部素材取自原图（pristine） ----
ZX, ZY = 1100, 255                    # 装配区左上角（原图坐标）
zone = im.crop((ZX, ZY, 1620, 1135))  # 520 x 880
B = zone.copy()

# 1) 鞋柜左移35px：原 [1140,690,1240,1130] -> [1105,690,1205,1130]
cab = im.crop((1140, 690, 1240, 1130))
B.paste(cab, (1105 - ZX, 690 - ZY))

# 2) 鞋柜让出的空档 + 旧门框左侧残影，填墙：
#    上段 y[255,690)：用门左边干净墙面 [1170,1215]
B.paste(im.crop((1170, 255, 1215, 690)), (1205 - ZX, 255 - ZY))
#    下段 y[690,1130]：用门右边干净墙面 [1590,1635]（同高度含踢脚线/地板）
B.paste(im.crop((1590, 690, 1635, 1130)), (1205 - ZX, 690 - ZY))

# 3) 正门改窄：含门套 [1220,255,1580,1090] (360宽) -> 300宽，居中 -> [1250,1550]
door = im.crop((1220, 255, 1580, 1090))
B.paste(door.resize((300, 835), Image.LANCZOS), (1250 - ZX, 255 - ZY))

# 4) 正门右侧让出的空档 [1550,1580]x[255,1090]：用 [1590,1620] 墙面填
B.paste(im.crop((1590, 255, 1620, 1090)), (1550 - ZX, 255 - ZY))

# ---- 整体贴回，外缘3px羽化 ----
mask = Image.new('L', B.size, 255).filter(ImageFilter.GaussianBlur(3))
im.paste(B, (ZX, ZY), mask)

im.save(OUT, quality=95)
print('saved', OUT, im.size)
