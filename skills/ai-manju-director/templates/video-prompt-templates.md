# 视频提示词模板与案例（RunningHub H3 ／ “图像1”五字段 ／ 即梦 ／ 可灵）

> 同一个镜头，分别写成四种平台格式，方便对照。案例：《绯璃》分镜 v2 的 **S3 荡吊灯翻盘**（4 秒，单镜头，用分镜图作首帧）。
> 语法依据：MiniMax H3 官方参考生成写作指南（HF 仓库 docs）；RunningHub 上的 H3 导演台类工作流；即梦 Seedance 2.0 使用手册（@图片N）；可灵 3.0 Omni（主体库，@引用）。各平台以当前官方说明为准，**提交前悬停或预览，确认每个编号指向的是哪张图**。

---

## §0 先选格式

| 你用的是 | 引用写法 | 用哪节 |
|---|---|---|
| RunningHub / ComfyUI 的 MiniMax H3 工作流（图像参数按 Picture 编号） | `<Picture N>` 上传图，`<Subject N>` 内容主体 | §2（官方六段式英文） |
| 工作流说明写着“图1为…/图像1是…”的中文工作流 | `图像1`／`图1` | §3（五字段中文） |
| 即梦／Seedance 2.0 全能参考 | `@图片1` `@视频1` `@音频1` | §4 |
| 可灵 3.0 Omni | 主体库 `@主体名`＋`@图片1` | §5 |

**转换规则**：四种格式的**镜头、时间点、台词、站位必须一一对应**，只换引用写法和段落结构。建议从同一份锚点文件用脚本拼装（项目里的 `06_video_prompts/_build.py` 就是这样做的）。

---

## §1 RunningHub 6 图槽位规划（单镜头图生视频）

一次生成 15 秒 6 个镜头，在 6 图工作流上效果差（项目实测）。推荐**按镜头生成**：每个镜头用分镜图作首帧，镜头之间在剪辑软件里拼接。

| 槽位 | 旧方案（整段 15 秒） | **新方案（按镜头＋四宫格＋道具合并板）** |
|---|---|---|
| Picture 1 | 绯璃设定板 | **本镜头首帧（分镜图）** |
| Picture 2 | 伯爵设定板 | 绯璃设定板 |
| Picture 3 | 十字链刃 | 伯爵设定板 |
| Picture 4 | 手杖剑 | **道具合并板**（上：十字链刃；下：手杖剑） |
| Picture 5 | 大厅主视图 | **大厅混合四宫格**（主图＋反打＋高机位俯视＋背景侧墙，见 04 §4.1） |
| Picture 6 | 风格帧 | 风格帧（首帧画风已经够稳时，可以换成尾帧或空着） |

- 新方案多出一个首帧，场景也从一个方向变成四个方向，槽位数量不变。
- 本镜头没出现的角色或道具，就不要上传，也不要写进提示词。槽位空着比塞无关图更好。
- 同一镜头抽卡时固定 seed，只改提示词，便于对比。
- **6 张图必须是同一种画风**：画风由首帧和参考图决定，提示词里的画风句只是兜底（05 §2.1）。光效（泛光、柔光）要先做在首帧上，成片再统一后期（15）。

---

## §2 RunningHub · MiniMax H3 官方六段式（英文）

### 模板
```text
subject_definitions:
<Subject 1> is [角色A英文名], the [woman/man] in <Picture 2>: [身份锚点英文：脸、发型发色、服装、配饰，非对称特征写明 left/right only]. Sheet background and layout are ignored.
<Subject 2> is [角色B], the [woman/man] in <Picture 3>: [身份锚点]. Sheet background and layout are ignored.
<Subject 3> is [道具1], the upper item in <Picture 4>: [外形、尺寸、材质].
<Subject 4> is [道具2], the lower item in <Picture 4>: [外形、尺寸、材质].
<Subject 5> is [场景] from <Picture 5>, a four-view spatial reference sheet, not a storyboard: top-left looks [方向1]; top-right looks [方向2] (left and right swapped); bottom-left faces [左墙]; bottom-right faces [右墙]. [物件清单英文，含 Not present: …]. Only its space, landmark positions, materials and lighting are used; never show a grid, panels or split screen.
<Subject 6> is the [画风名] of <Picture 6>: [画风要点]. Only its style is used, not its characters or composition.

summary:
[reference generation] Starting from <Picture 1> as the first frame, in <Subject 5>, [一句话概括本镜头发生什么].

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - [保留项].
<Subject 2> (appears in [Shot 1]): fully_preserved - [保留项].
<Subject 3> (appears in [Shot 1]): fully_preserved - [保留项].
<Subject 4> (appears in [Shot 1]): fully_preserved - [保留项].
<Subject 5> (appears in [Shot 1]): fully_preserved - landmark positions and materials are retained.
<Subject 6> (appears in [Shot 1]): attribute_transfer - only rendering style is transferred.

detailed_description:
The target video is a [时长]-second 16:9 [类型] in <Subject 6>[画风补充]. No subtitles, text, UI, watermarks, logos or split screen. The video begins exactly on <Picture 1> and keeps its composition, character positions and lighting at the start.
[Shot 1] [机位：位置、焦段、角度、运镜]. [起始状态，与首帧一致] → [动作，按时间顺序，写清左右手和方向] → [结束状态]. [光影变化]. [对白（如有）：<Subject N> (S1) says, <d>[Chinese]台词。</d>]

overall_soundscape:
[环境声底]; [动作音效按时间顺序]; [人声：喘息/台词的质感].

non_diegetic_music:
None.
```

### 案例：S3 荡吊灯翻盘（4 秒）
**上传**：Picture 1＝`05_storyboard/frames_v2/SEG01A_S3.png`（首帧）｜Picture 2＝C01 绯璃设定板｜Picture 3＝C02 伯爵设定板｜Picture 4＝P00 道具合并板｜Picture 5＝E01 四宫格（干净版）｜Picture 6＝STYLE 风格帧
```text
subject_definitions:
<Subject 1> is Feili, the young woman in <Picture 2>: cool and beautiful, about 22, large crimson eyes, waist-length silver-white hair fading to sakura pink at the ends, wispy bangs; black leather choker with a silver cross pendant, oversized black hooded jacket, white tank top, black pleated mini skirt with a wide silver-buckle belt, black thigh garter on her left thigh only, black knee socks, black patent platform loafers. Sheet background and layout are ignored.
<Subject 2> is Count Viktor, the man in <Picture 3>: tall and slender, pale, slicked-back black hair with one silver-white streak at the right temple only, dark gold eyes, gold monocle on the left eye only; burgundy velvet tuxedo jacket with black satin peak lapels, black waistcoat, white shirt, black bow tie with a dark red gem, black leather gloves. Sheet background and layout are ignored.
<Subject 3> is Feili's cross chain blade, the upper item in <Picture 4>: a 25 cm silver cross blade with faintly glowing pink vine etching, attached by its top ring to a 3 m fine black steel chain ending in a black-leather-wrapped silver hand ring.
<Subject 4> is the Count's sword, the lower item in <Picture 4>, drawn state only: a dark gold grip with a spread-winged bat pommel and a dark red gem, no crossguard, a slim straight 75 cm silver blade. The ebony sheath never appears.
<Subject 5> is the castle banquet hall at night from <Picture 5>, a four-view spatial reference sheet, not a storyboard: top-left looks from the entrance to the red-carpeted double staircase at the back; top-right looks from the staircase to the gilded entrance doors (left and right swapped); bottom-left faces the left wall of five arched stained-glass windows with red velvet drapes; bottom-right faces the right wall with the marble fireplace, the gilded mirror and the long table with a crystal champagne tower. The largest crystal chandelier hangs lowest, directly above the open center of a mirror-polished black-and-white checkerboard floor. Not present: no doorway or window on the right wall, no pillar in the open center. Only its space, landmark positions, materials and lighting are used; never show a grid, panels or split screen.
<Subject 6> is the painterly 3D animation style of <Picture 6>: hand-painted oil brushstrokes over 3D forms, planar shadows, light hand-drawn outlines, warm gold candlelight against cold blue moonlight. Only its style is used, not its characters or composition.

summary:
[reference generation] Starting from <Picture 1> as the first frame, in <Subject 5>, <Subject 1> swings on <Subject 3> wrapped around the central chandelier, sails over <Subject 2> through a shaft of moonlight and lands behind him.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - face, two-tone hair, choker, jacket, skirt and left-thigh garter are retained.
<Subject 2> (appears in [Shot 1]): fully_preserved - face, right-temple streak, left-eye monocle, burgundy tuxedo and gloves are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - cross blade, pink glow and black chain are retained.
<Subject 4> (appears in [Shot 1]): fully_preserved - bat pommel, no crossguard and slim blade are retained.
<Subject 5> (appears in [Shot 1]): fully_preserved - chandelier, stained-glass windows and floor are retained.
<Subject 6> (appears in [Shot 1]): attribute_transfer - only rendering style is transferred.

detailed_description:
The target video is a 4-second 16:9 night fight shot in <Subject 6>, gothic luxury art direction with hand-drawn 2D effects; not a photograph, not glossy game CG. No subtitles, text, UI, watermarks, logos or split screen. The video begins exactly on <Picture 1> and keeps its composition, character positions and lighting at the start.
[Shot 1] A 14mm ultra-wide camera lies on the checkerboard floor directly below the central chandelier, looking straight up, and slowly tilts to follow her. At the start <Subject 1> hangs from the black chain of <Subject 3>, which is wrapped twice around the chandelier's gilded frame; she grips the hand ring with her right hand and the chain with her left, her body at the top of the arc on the left of frame, inside a cold blue moonbeam from the stained-glass windows. <Subject 2> stands in the lower right foreground, looking up, gloved right hand holding <Subject 4> low. She swings in a wide arc from left to right over his head, her silver-pink hair and jacket streaming behind her, the chandelier crystals shaking and scattering small sparkles; at the lowest point the camera drops to half speed for one beat as she passes above him, then she releases the chain, flips once and lands crouched on the floor behind him on the right, one knee down, the chain whipping back into her left hand. The cold moonlight now covers her side of the frame while warm candlelight stays on his. He has only begun to turn his head toward her when the shot ends.

overall_soundscape:
Large reverberant hall ambience with a faint crackle of the fireplace; the chain rattles taut against the chandelier frame; a rising whoosh as she swings; crystals tinkle and a few fall and shatter on the marble; a soft slap of her loafers and one knee on marble as she lands; a short sharp exhale from her on release.

non_diegetic_music:
None.
```
> 实测 5,308 字符，低于 H3 的 7,000 上限。
> 首帧那一句（`begins exactly on <Picture 1>`）的写法，以你所用工作流的首帧说明为准。有的工作流单独设了首帧输入口，那就不占 Picture 编号。

---

## §3 “图像1”五字段中文（原技能格式；也适用于写着“图1为…”的中文工作流）

### 模板
```text
【参考图像锚定】

图像1是本镜头的首帧画面，视频从这一帧开始，开头保持它的构图、人物位置与光影。
图像2是[角色A]的角色设定板，只用于其面部特征、[发型发色]、[服装材质款式]、[配饰（写明左右）]与身材比例；忽略设定板的灰色背景、站姿与多视图排版。
图像3是[角色B]的角色设定板，……（同上）。
图像4是道具合并板：上方是[道具1]，下方是[道具2]；只取外形、材质与尺寸比例，忽略背景与摆放方式。
图像5是[场景]的四方向空间参考拼图，不是分镜也不是漫画，不要生成分格或分屏：左上＝[方向1]；右上＝[方向2]（左右对调）；左下＝[左墙]；右下＝[右墙]。只取空间结构、陈设样式与位置、材质和光影。[物件清单，含“不存在：……”]
图像6是画风参考，只取画风、笔触、色彩与光影质感，不取其中的人物与构图。

【分镜】

画风：[风格串]＋[尾句]。
人物初始站位与空间关系：[与首帧一致的站位、朝向、距离、地标与道具状态；左右按画面写]。环境音：[声音]。

镜头1：[主题]（共1机位·约[N]秒）。
- [机位A·空间地标+景别+角度+运镜]：[起始状态]→[动作]→[结束状态]。

【Speaker 声线设定】

S1（[角色A]）：[音色、语速、本段情绪；无台词时写“本段无台词，只有……”]。

【禁止项】

文字/UI/水印/Logo/角标/可读文字/真实UI/分格/分屏/画中画

【强制声明】

无背景音乐,仅保留环境音与人声和音效;画面禁字幕/文字/水印/Logo;禁止可读文字(指画面字幕文字,不含人声台词)
```

### 案例：S3 荡吊灯翻盘（4 秒）
**上传顺序**：图像1＝S3 分镜图（首帧）｜图像2＝绯璃设定板｜图像3＝伯爵设定板｜图像4＝道具合并板｜图像5＝大厅四宫格｜图像6＝风格帧
```text
【参考图像锚定】

图像1是本镜头的首帧画面，视频从这一帧开始，开头保持它的构图、人物位置与光影。
图像2是绯璃的角色设定板，只用于她的面部特征、银白及腰长发与樱粉发尾、齐眉空气刘海、服装材质款式（黑色oversize连帽夹克、白色低领背心、黑色百褶短裙配银方扣宽皮带、黑色及膝袜、黑色漆皮厚底乐福鞋）、配饰（黑皮项圈正中银十字吊坠；腿环只在左大腿）与身材比例；忽略设定板的灰色背景、站姿与多视图排版。
图像3是维克多伯爵的角色设定板，只用于他的面部特征、发型（乌黑后梳短发，只有右鬓一缕银白挑染）、服装（深酒红天鹅绒晚礼服配黑色缎面戗驳领、黑色领结中央暗红宝石、黑色皮手套）、配饰（金框单片眼镜只在左眼）与身材比例；忽略设定板的灰色背景、站姿与多视图排版。
图像4是道具合并板：上方是绯璃的十字链刃（25厘米银色十字刃，刃面樱粉色藤蔓微光，上端圆环连着3米黑色细链，链尾黑皮银握环）；下方是伯爵的手杖剑，视频中只出现出鞘的细剑（暗金握柄、展开双翼的蝙蝠杖头嵌暗红宝石、没有护手、75厘米细长银色剑身），不出现杖鞘。只取外形、材质与尺寸比例。
图像5是伯爵城堡宴会大厅的四方向空间参考拼图，不是分镜也不是漫画，不要生成分格或分屏：左上＝从入口看向后方红毯大楼梯；右上＝从楼梯看向前方入口大门（左右对调）；左下＝正对左墙五扇拱形彩窗；右下＝正对右墙的壁炉、金框大镜与香槟塔长桌。只取空间结构、陈设样式与位置、材质和光影。最大的主水晶吊灯吊得最低，位于中央空地正上方；地面是镜面黑白棋盘格大理石。不存在：右墙没有门洞和窗户，中央空地没有立柱。
图像6是画风参考，只取画风、笔触、色彩与光影质感，不取其中的人物、武器与构图。

【分镜】

画风：绘画感3D动画风格，立体造型表面覆盖可见的手绘油画笔触与颜料肌理，块面化阴影，轮廓带轻微手绘描线，哥特式奢华城堡美术，暖金烛光与冷蓝月光交汇，2D手绘特效叠加，不是写实照片，不是光滑游戏CG，高品质动画剧集美术，电影质感，光影层次感，高级的氛围感。
人物初始站位与空间关系：与首帧一致。绯璃挂在十字链刃的黑链上，黑链在主吊灯的镀金骨架上缠了两圈，她右手握链尾握环、左手抓链条，身体在弧线最高点、位于画面左侧，处在左墙彩窗射进来的冷蓝月光光柱里；伯爵站在画面右下前景，仰头看她，戴手套的右手低握出鞘细剑。环境音：空旷大厅的混响，远处壁炉轻微的噼啪声。

镜头1：荡吊灯翻盘（共1机位·约4秒）。
- [机位A·中央主吊灯正下方贴地·14mm超广角仰拍·缓慢跟摇]：她从画面左侧沿大弧线荡向右侧，从伯爵头顶掠过，银粉长发和夹克下摆向后飘起，吊灯水晶剧烈摇晃、洒下细小闪光；经过他正上方时降为半速一拍，随后她松开链条，空中翻转一圈，单膝跪地落在他身后的画面右侧，黑链甩回她左手。冷蓝月光铺满她那一侧，暖金烛光留在他那一侧；镜头结束时，他才刚开始转头看向她。

【Speaker 声线设定】

S1（绯璃）：本段无台词，只在松开链条时有一声短促有力的呼气，年轻女性，冷静克制。

【禁止项】

文字/UI/水印/Logo/角标/可读文字/真实UI/分格/分屏/画中画

【强制声明】

无背景音乐,仅保留环境音与人声和音效;画面禁字幕/文字/水印/Logo;禁止可读文字(指画面字幕文字,不含人声台词)
```

---

## §4 即梦 · Seedance 2.0（@图片N）

规则：开头逐行写清每个 @ 的用途，**人物和场景分开写**；之后写动作、镜头、光影、声音；最后写约束。
```text
@图片1 作为首帧，保持画面构图、人物位置与光影
@图片2 是绯璃的人物形象参考，保持面部、银白发樱粉发尾、黑色连帽夹克和百褶裙一致，腿环只在左大腿
@图片3 是维克多伯爵的人物形象参考，保持面部、右鬓一缕银白挑染、左眼单片眼镜、酒红天鹅绒晚礼服和黑手套一致
@图片4 道具参考：上方是十字链刃，下方是伯爵的蝙蝠杖头细剑（没有护手）
@图片5 是同一座宴会大厅四个方向的空间参考拼图，仅作空间参考，不要按格演绎，不要分屏
绘画感3D动画风格，可见手绘油画笔触。镜头贴在大厅中央吊灯正下方的地面，14mm超广角仰拍，缓慢跟摇。绯璃挂在缠住吊灯的黑链上，从画面左侧沿大弧线荡过伯爵头顶，银粉长发向后飘起，吊灯水晶摇晃闪光；经过他正上方时慢动作一拍，随后她松手翻转一圈，单膝落地在他身后右侧，黑链甩回左手。冷蓝月光铺满她那一侧，暖金烛光留在他那一侧。音效：链条绷紧声、破风声、水晶碰撞碎落声、落地声、她一声短促呼气，无背景音乐。画面无字幕无文字无水印，人物面部稳定不变形，同一角色服装一致。
```

## §5 可灵 · 3.0 Omni（主体库＋@引用）

可灵的做法和 6 图工作流不同：**先建主体**，每个主体可以传 2–4 张多角度图，提示词里用 @ 调用。
| 主体 | 上传 | 说明 |
|---|---|---|
| 绯璃 | 设定板裁成 4 张：头像特写、正面、侧面、背面 | 面部特写单独一张，不要拼在全身图里 |
| 维克多 | 同上 | |
| 宴会大厅 | **四向视图 4 张单图**（不用四宫格） | 场景作为主体，四个方向都能锁住 |
| 首帧 | S3 分镜图（作图片参考或首帧） | |
```text
@图片1 作为首帧。@绯璃 挂在缠住吊灯的黑色细链上，从画面左侧沿大弧线荡过 @维克多 头顶，在 @宴会大厅 中央主吊灯下方……（动作、镜头、光影、音效同 §4）。绘画感3D动画风格，可见手绘油画笔触。保持无字幕，不要生成水印，外观与参考保持一致，不换脸不变形。
```
> 可灵参考生视频模式要求 2–4 张参考图；只有 1 张图时改用图生视频。

---

## §6 四种格式速查

| 项目 | H3（RunningHub） | 五字段“图像N” | 即梦 Seedance | 可灵 Omni |
|---|---|---|---|---|
| 图片引用 | `<Picture N>` | `图像N` | `@图片N` | `@图片N`／`@主体名` |
| 内容主体 | `<Subject N>` 先定义再使用 | 写在“参考图像锚定”里 | 写在 @ 那一行 | 主体库 |
| 首帧 | 写明 begins on `<Picture N>`，或用工作流的首帧口 | “图像1是本镜头的首帧” | `@图片1 作为首帧` | 首帧／图片参考 |
| 多镜头 | `[Shot N] At 00:0X.000`（第一镜不写时间） | 镜头N＋机位A/B | 一条提示词只写一种运镜更稳 | 时间轴“第N秒，……” |
| 台词 | `<Subject N> (S1) says, <d>[Chinese]…。</d>` | `<角色> (S1) says:` ＋ `<d>…</d>` | 直接写“她说：……” | “角色（语气）：台词” |
| 语言 | 结构英文，台词原语言 | 中文 | 中文 | 中文为主 |
| 上限 | 提示词 ≤7000 字符；≤9 图 | 看工作流 | 看平台 | 2–4 张参考图 |

---

## §7 在 RunningHub 验证四宫格（第一次用时做一次）

> **四宫格声明要按格写清物件**（每格的物件、数量、左右位置，外加“不存在”清单），每个镜头再标明“背景＝哪面墙”。只写“左上＝北向”，模型照样会脑补。完整写法见 [ref 04 §4.1](../references/04-scene-prop-assets.md) 和 [办公室案例](../examples/04-office-scene-bible.md)。

1. 选一个**会露出新墙面的运镜**（比如从主视方向摇到右墙），只生成 4 秒，768p。
2. 跑两版，其他都不变：①Picture 5＝四宫格；②Picture 5＝主视图。固定 seed。
3. 检查：有没有分屏、分格或画中画；摇到右墙时，壁炉、金镜、长桌是否和四宫格右下格一致；有没有凭空多出东西。
4. 出现分屏的话：提示词里把“不是分镜，不要分格分屏”提到 Subject 5 定义的最前面，禁止项加上“分格/分屏”；还不行，就改用“首帧＋单张最接近方向的视图”。

---

## 十段式表演导演模板（v1.9，详见 references/16）

```
【全局设定】<帧率>，<胶片颗粒>，<片种>。<季节/天气/地点>；<背景物件，含一个画边的具体物件>。<光的性质>，<饱和度/对比>，保留<皮肤/细纹/衣料等质感>，无磨皮。轴线：<A>在左，<B>在右。<机位哲学：固定/手持/硬切>。

【人物与表演】<A>：<年龄、原创面孔、发型、服装>；<情绪方向>；<动作动机：不是…，而是…>。
<B>：同上。

【表演控制原则】<A>不是<默认演法>，而是<真实内心>。情绪通过<失败的行为1>、<失败的行为2>泄漏。视线：<看哪里、看多久、在哪个词上移开>；不可<上限>，也不可<下限>。<一条手部动作线：抬起→悬停→下降>。<词级表演：哪个词重/轻/快/慢>。打断的触发：<听见什么就做什么>。

【连续性】<脸/发型/服装/湿润程度一致>。<情绪物理量的时间表：何时开始、何时到什么程度，禁止突然出现>。切镜只改景别，不改站位、朝向和手的状态。

【面部动作单元】<A>：<AU编号+中文描述，强度>。<B>：<AU…，随时间是否加强>。

【交互规则】破折号表示被打断；重叠<0.1–0.35>秒；不要整齐轮流；不要补全没说完的句子。<重复动作每一次的不同>。

【镜头N｜起–止秒】<焦距>，<景别/越肩>。
<起–止秒>：<动作>→<台词逐字>→<语气>→<对方反应>。（每个节拍只发生一件事；写明切点在哪个词上）

【声音设计】<口音/声线>；<情绪靠什么声音表现>；保留<吸气/吞咽/衣料/环境声>；不要背景音乐和旁白。

【禁止项】不要字幕、文字、水印；不要模仿真人面孔、不要引用片名；<本场最可能出错的表演>；<不要改变剧情的动作>；不要面孔漂移、手指畸形、口型错位、眼泪突然出现。

核心要求：<一到两句：关系变化＋观众应得到的感受>。
```
