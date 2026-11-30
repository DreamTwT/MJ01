from PIL import Image, ImageFilter
import numpy as np

SRC = 'E01_reverse_south_v12.jpg'
OUT = 'E01_reverse_south_v14.jpg'

im = Image.open(SRC).convert('RGB')

def soft_paste(base, content, xy, feather=2):
    w, h = content.size
    mask = Image.new('L', (w, h), 255)
    if feather > 0:
        mask = mask.filter(ImageFilter.GaussianBlur(feather))
    base.paste(content, xy, mask)

# ===== 先取全部素材（原图状态，全部在界内） =====
C0       = im.crop((570, 365, 648, 575))   # 鞋柜及两侧
fillc    = im.crop((826, 365, 848, 575))   # 鞋柜让位后的填充（两门间墙面）
door_src = im.crop((623, 128, 820, 555))   # 正门含门套 197x427
wallL1   = im.crop((600, 128, 632, 368))   # 门左侧墙面（上段用，就地取色）
wallB2L  = im.crop((630, 368, 634, 555))   # 门左侧墙面（下段用，4px拉伸）
wallR    = im.crop((825, 128, 858, 555))   # 两门之间墙面（右侧填充用）33x427
wall_top = im.crop((806, 55, 842, 612))    # 卫生间门抹除用
old_slab = np.asarray(im.crop((880, 150, 898, 540))).reshape(-1, 3).mean(0)

# ===== 1) 鞋柜左移10px =====
casm = Image.new('RGB', (88, C0.size[1]))
casm.paste(C0, (0, 0))
casm.paste(fillc.resize((10, C0.size[1]), Image.LANCZOS), (78, 0))
soft_paste(im, casm, (560, 365), feather=2)

# ===== 2) 正门改窄到140，左右填墙，覆盖旧门套 =====
door_n = door_src.resize((140, 427), Image.LANCZOS)
band1 = Image.new('RGB', (205, 240))        # y[128,368] x[620,825]
band1.paste(wallL1, (0, 0))                 # 左填32px（就地墙面）
band1.paste(door_n.crop((0, 0, 140, 240)), (32, 0))
band1.paste(wallR.crop((0, 0, 33, 368)).resize((33, 240), Image.LANCZOS), (172, 0))
soft_paste(im, band1, (620, 128), feather=2)
band2 = Image.new('RGB', (191, 187))        # y[368,555] x[634,825]
band2.paste(wallB2L.resize((18, 187), Image.LANCZOS), (0, 0))   # 左填18px
band2.paste(door_n.crop((0, 240, 140, 427)), (18, 0))
band2.paste(wallR.crop((0, 240, 33, 427)).resize((33, 187), Image.LANCZOS), (158, 0))
soft_paste(im, band2, (634, 368), feather=2)

# ===== 3) 卫生间门：抹旧换新 =====
new_src = np.asarray(im.crop((665, 150, 780, 540))).reshape(-1, 3).mean(0)
gain = np.clip(old_slab / np.maximum(new_src, 1), 0.75, 1.3)
gain = 1 + (gain - 1) * 0.35

erase_fill = wall_top.resize((918 - 850, 612 - 55), Image.LANCZOS)
soft_paste(im, erase_fill, (850, 55), feather=2)

d2 = im.crop((652, 128, 792, 555)).resize((96, 470), Image.LANCZOS)
arr = np.asarray(d2).astype(np.float32) * gain
d2 = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
soft_paste(im, d2, (844, 130), feather=3)

im.save(OUT, quality=95)
print('saved', OUT)
