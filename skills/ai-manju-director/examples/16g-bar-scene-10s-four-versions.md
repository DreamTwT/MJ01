# 示例 16g · 雨夜酒馆 10 秒：四个版本（中文／英文 × Foyege 格式／MiniMax 格式）

> 用户需求：20 秒生成太慢，要 10 秒版；同一场戏出四个版本做对比。
> 剧情只取 16f 最核心的一段：她问出口 → 他打断 → 说不出“我” → 用“多带件外套”代替“别走” → 她答应，落泪。
> 台词从 15 句减到 7 句，卡壳从三次减到两次，切镜三个镜头、两次硬切。指令越少，执行率越高。

> ⚠ 更正：C／D 用的是全英文描述，不是本技能的 H3 写法。本技能的 H3 格式是 ref 09／ref 12 的**中文五字段**（只有台词放 `<d>`），示例见 [16h §7](16h-doorway-key-20s.md)。

| 版本 | 台词语言 | 格式 | 用途 |
|---|---|---|---|
| A | 中文 | Foyege 原文格式（中文分段 + 时间段） | 主力 |
| B | 英文 | Foyege 原文格式（中文说明 + 英文台词，和原文完全同构） | 测试“是不是中文的问题” |
| C | 中文 | MiniMax 官方格式（英文描述 + 三个字段） | 对比格式 |
| D | 英文 | MiniMax 官方格式 | 对比格式 |
| E | 中文 | Foyege 格式，与 B 同构（台词单独一行加引号） | 用户指定 |

建议测试顺序：**A → B**（看语言的影响）→ **C／D**（看格式的影响）。同一版本至少抽 2 次再下结论。

MiniMax 格式版说明：`[Shot]` 只用在真正的切镜处（全片 3 个），**不再按句拆**；镜头内部用 “while／as／at the same time” 描写两个人同时发生的动作，保证并行表演。

---

## A · Foyege 格式 · 中文台词

```
【台词规则】本提示词中，只有 <d></d> 标签里的文字是角色说出口的台词，必须由标签前写明的那个人一字不差地说出，不增不减。标签以外的所有文字都是表演和画面说明，任何人都不能念出来。全片只有7句台词。林夏是女声，周屿是男声。

【全局设定】10秒，24fps，轻微35mm胶片颗粒，真人实拍，华语都市文艺片的自然主义表演风格，带一点90年代港片的色调。深夜，下着细雨，一家很小的酒馆靠窗的双人卡座，两人隔着旧木小桌面对面坐着，桌上两瓶棕色啤酒。头顶一盏钨丝吊灯，琥珀色暖光照亮两人的脸；身后窗外是虚焦的猩红色和青绿色霓虹光斑，没有可读文字。保留皮肤纹理、泪光和发丝，不美颜、不磨皮。女生始终在左，男生在右，视线准确。全片只有两次硬切；每个镜头内部是连续不断的长镜头，机位近乎固定，镜头内部绝不切换。

【人物与表演】林夏：23岁中国女大学生，原创面孔，长相好看但真实；深棕色锁骨发、轻薄八字刘海，双耳小银圈耳环，奶油白马海毛短开衫。她明早就要去外地工作，今晚终于鼓起勇气问他。她不是撒娇，也不是责备，是怕自己一停下就没勇气说完，所以越说越快。
周屿：24岁中国男大学生，原创面孔，长相好看但真实，不戴眼镜；黑色蓬松纹理碎盖，左耳黑色小耳钉，深蓝色做旧牛仔夹克。他喜欢了她四年，但知道自己给不了她留下的理由，所以不让她把问题问完。他不是冷淡，声线低、干、音量小，像一口气堵在喉咙里；眼神偶尔靠近她，又在接触前后落到酒瓶或桌面上。

【表演控制原则】周屿打断林夏，是因为听出她下一句就是只要他开口她就不走，问出口他就必须回答。他打断时右手离开酒瓶，抬到桌面上方，掌心松弛地朝向她，悬停，不是命令，是无力地请她别说下去；最后说完那句完整的话后，手失去力气，慢慢落回瓶旁。他想说真话时卡在第一个字上：先形成口型，再出现无声的气流或失败的吸气，喉结轻动，然后吞咽，把句子换成照顾她的话。只有在照顾她的时候，他的话才说得完整。
林夏双手握着自己的酒瓶，被打断时手指收紧；眉毛内侧逐渐上扬，下眼睑逐渐绷紧积泪；身体只轻微前倾。她听懂他那句照顾的话就是答案，于是放弃，用一个笑答应下来。
男演员保持低强度AU1、AU4、AU7、AU15、AU23，不要形成明显哭脸。
女演员随情绪逐渐加强AU1、AU4、AU7、AU15、AU17、AU25，但不能从第一秒开始哭。

【抢话与并行表演规则】台词末尾的破折号表示话没说完就被打断。声音重叠0.15—0.35秒；被抢的人在被盖过的那一刻还在说最后一个字，然后才停下；抢话的人在对方说到后半句时就已经吸气、嘴唇微张，提前准备开口。两个人同时在演，不是轮流演：说话的人说话时，听的人一直有反应，不能定住等自己的台词。不要整齐的一人一句，不得补全没说完的句子。周屿两次说不出口的启动必须不同：第一次接近耳语；第二次之前有一次浅而失败的吸气，几乎只剩口型。是声门被堵住，不是结巴。

【连续性】周屿的眼睛不红、不湿、不落泪。林夏的泪水逐步积聚，直到镜头三才有一滴自然滑落，之前没有泪痕。光向、霓虹颜色、景深和白平衡连续。切镜只改变景别，不改变坐位和手的前后状态。

【镜头一 | 0.00—4.40秒】
50mm中近景双人构图，平视侧拍，林夏在左，周屿在右，吊灯在两人之间。
0.00—2.40秒：林夏身体前倾几厘米，眉毛内侧抬起，下眼睑开始积泪，越说越快，最后一个字刚出口就被打断。她说到后半句时，周屿已经先吸了一口气，嘴唇微张。
林夏（女声，越说越快）：<d>[Chinese] 你要是让我留下，我——</d>
2.20—3.00秒：周屿压在她最后一个字上抢入，声音重叠约0.2秒，低、轻，几乎是在求她。同时他的右手离开酒瓶，抬到桌面上方，掌心朝向她，悬停。
周屿（男声，很低）：<d>[Chinese] 别问。</d>
林夏的声音被盖过，嘴唇停在没说完的口型上，握瓶的手指收紧。
3.00—4.40秒：林夏吸了一口气，想再开口，只说出两个字就自己停下。周屿的手仍悬在半空，目光落在桌面上。
林夏（女声，气声）：<d>[Chinese] 可是——</d>
硬切到周屿近景。

【镜头二 | 4.40—7.80秒】
85mm周屿越肩近景，林夏的深棕色头发和奶油白开衫的肩膀是左侧虚化前景，周屿清晰对焦。
4.40—5.20秒：周屿低头，第一次尝试，接近耳语，嘴唇张开，声音却消失在喉咙里。同时前景的林夏身体微微前倾，在等他说下去。
周屿（男声，耳语）：<d>[Chinese] 我—</d>
5.20—6.00秒：他浅浅吸了一口气，吸到一半就断了，第二次尝试，几乎只剩口型，喉结轻动，完成一次吞咽。同时前景的林夏屏住了呼吸。
周屿（男声，几乎无声）：<d>[Chinese] 我……</d>
6.00—7.80秒：他终于说出一句完整的话，平静、温和；前半句稍快，后半句更慢、更低；说到最后两个字时抬眼看了她一下，不到半秒就移开。他说话的同时，前景林夏的肩膀慢慢松了下来。说完，悬着的右手失去力气，落回瓶旁。
周屿（男声，平静温和）：<d>[Chinese] ……那边冬天冷，多带件外套。</d>
硬切到林夏近景。

【镜头三 | 7.80—10.00秒】
85mm林夏近景，周屿只剩画面右边缘一小块虚化的牛仔夹克。
7.80—8.30秒：林夏被这句话击中，停顿约0.5秒，嘴唇先抿紧，眉毛内侧保持上扬，不说话。
8.30—9.60秒：她的嘴角慢慢挤出一个笑，眼睛没有笑；第一个字很短，后半句像在重复他的话，又像在答应别的事。说到最后两个字时，一滴泪从眼角自然滑落，她没有去擦。
林夏（女声，轻快里发颤）：<d>[Chinese] 好。我多带件外套。</d>
9.60—10.00秒：她看着他，嘴唇微张，眼睛湿润，直接结束。

【声音设计】自然的普通话对白，年轻的声音，不模仿现实演员的声线。林夏偏轻、带气声，情绪通过语速加快、呼吸变浅、尾音发颤表现，不哭腔。周屿低沉、干涩、音量很轻，卡壳通过声门堵塞、气息消失和吞咽表现。保留吸气、吞咽、衣料摩擦、窗外细雨声和远处模糊的人声。不要背景音乐和旁白。

【禁止项】不要字幕、文字、水印和Logo。不要念出任何表演说明，不要说出 <d></d> 以外的任何句子，不要让一个人说另一个人的台词。周屿不要哭、不要红眼、不要悲伤脸、不要大幅摇头、不要用力挥手。林夏在镜头三之前不流泪，不抽泣，不撒娇。不要整齐的轮流发言。不要拥抱、牵手、亲吻或表白，两人始终隔着桌子。不要面孔漂移、服装变化、手指畸形、口型错位、视线漂移或眼泪突然出现。

核心要求：她越接近那个问题，他的话越碎。观众应该从他说不出口的停顿和那句让她多带外套的话里，听懂他其实在说别走；也应该从她那一个好字里，看到她决定不再问了。
```

---

## B · Foyege 格式 · 英文台词（中文说明 + 英文台词，与原文同构）

```
【全局设定】10秒，24fps，轻微35mm胶片颗粒，真人实拍，自然主义独立电影的表演风格，带一点90年代港片的色调。深夜，下着细雨，一家很小的酒馆靠窗的双人卡座，两人隔着旧木小桌面对面坐着，桌上两瓶棕色啤酒。头顶一盏钨丝吊灯，琥珀色暖光照亮两人的脸；身后窗外是虚焦的猩红色和青绿色霓虹光斑，没有可读文字。保留皮肤纹理、泪光和发丝，不美颜、不磨皮。女人始终在左，男人在右，视线准确。全片只有两次硬切；每个镜头内部是连续不断的长镜头，机位近乎固定，镜头内部绝不切换。

【人物与表演】女人：23岁华裔女性，原创面孔，长相好看但真实；深棕色锁骨发、轻薄八字刘海，双耳小银圈耳环，奶油白马海毛短开衫。她明早就要搬去另一个城市工作，今晚终于鼓起勇气问他。她不是撒娇，也不是责备，是怕自己一停下就没勇气说完，所以越说越快。
男人：24岁华裔男性，原创面孔，长相好看但真实，不戴眼镜；黑色蓬松纹理碎盖，左耳黑色小耳钉，深蓝色做旧牛仔夹克。他喜欢了她四年，但知道自己给不了她留下的理由，所以不让她把问题问完。他不是冷淡，声线低、干、音量小，像一口气堵在喉咙里；眼神偶尔靠近她，又在接触前后落到酒瓶或桌面上。

【表演控制原则】男人打断女人，是因为听见“stay”就知道她下一句是她会留下，问出口他就必须回答。他打断时右手离开酒瓶，抬到桌面上方，掌心松弛地朝向她，悬停，不是命令，是无力地请她别说下去；最后说完那句完整的话后，手失去力气，慢慢落回瓶旁。他想说真话时卡在代词“I”上：先形成口型，再出现无声的气流或失败的吸气，喉结轻动，然后吞咽，把句子换成照顾她的话。只有在照顾她的时候，他的话才说得完整。
女人双手握着自己的酒瓶，被打断时手指收紧；眉毛内侧逐渐上扬，下眼睑逐渐绷紧积泪；身体只轻微前倾。她听懂他那句照顾的话就是答案，于是放弃，用一个笑答应下来。
男演员保持低强度AU1、AU4、AU7、AU15、AU23，不要形成明显哭脸。
女演员随情绪逐渐加强AU1、AU4、AU7、AU15、AU17、AU25，但不能从第一秒开始哭。

【抢话与并行表演规则】破折号“—”表示台词没说完就被打断。声音重叠0.15—0.35秒；被抢的人在被盖过的那一刻还在说最后一个词，然后才停下；抢话的人在对方说到后半句时就已经吸气、嘴唇微张。两个人同时在演，不是轮流演：听的人一直有反应，不能定住等自己的台词。不要整齐的一人一句，不得补全没说完的句子。男人的两次“I—”必须不同：第一次接近耳语；第二次之前有一次浅而失败的吸气，几乎只剩口型。不是喜剧口吃。

【连续性】男人的眼睛不红、不湿、不落泪。女人的泪水逐步积聚，直到镜头三才有一滴自然滑落，之前没有泪痕。光向、霓虹颜色、景深和白平衡连续。切镜只改变景别，不改变坐位和手的前后状态。

【镜头一 | 0.00—4.40秒】
50mm中近景双人构图，平视侧拍，女人在左，男人在右。
0.00—2.40秒：
女人身体前倾几厘米，眉毛内侧抬起，下眼睑开始积泪，越说越快：
"If you asked me to stay, I'd—"
“stay”带着恳求，“I'd”刚出口就被打断。她说到“stay”时，男人已经先吸了一口气，嘴唇微张。
2.20—3.00秒：
男人压在“I'd”上抢入，声音重叠约0.2秒，低、轻，几乎是在求她：
"Don't."
同时他的右手离开酒瓶，抬到桌面上方，掌心朝向她，悬停。女人的声音被盖过，嘴唇停在没说完的口型上，握瓶的手指收紧。
3.00—4.40秒：
女人吸了一口气，想再开口：
"But—"
只说出一个词就自己停下。男人的手仍悬在半空，目光落在桌面上。
硬切到男人近景。

【镜头二 | 4.40—7.80秒】
85mm男人越肩近景，女人的深棕色头发和奶油白开衫的肩膀是左侧虚化前景。
4.40—5.20秒：
男人低头，第一次尝试：
"I—"
接近耳语，嘴唇张开，声音消失在喉咙里。同时前景的女人身体微微前倾，在等他说下去。
5.20—6.00秒：
他浅浅吸了一口气，吸到一半就断了，第二次尝试：
"I..."
几乎只剩口型，喉结轻动，完成一次吞咽。同时前景的女人屏住了呼吸。
6.00—7.80秒：
他终于说出一句完整的话，平静、温和：
"...It gets cold up there. Bring a coat."
“It gets cold up there”稍快；“Bring a coat”更慢、更低；说到“coat”时抬眼看了她一下，不到半秒就移开。他说话的同时，前景女人的肩膀慢慢松了下来。说完，悬着的右手失去力气，落回瓶旁。
硬切到女人近景。

【镜头三 | 7.80—10.00秒】
85mm女人近景，男人只剩画面右边缘一小块虚化的牛仔夹克。
7.80—8.30秒：
女人被这句话击中，停顿约0.5秒，嘴唇先抿紧，眉毛内侧保持上扬。
8.30—9.60秒：
她的嘴角慢慢挤出一个笑，眼睛没有笑：
"Okay. I'll bring a coat."
“Okay”很短；后半句像在重复他的话，又像在答应别的事。说到“coat”时，一滴泪从眼角自然滑落，她没有去擦。
9.60—10.00秒：
她看着他，嘴唇微张，眼睛湿润，直接结束。

【声音设计】原生生成自然的美式英语对白，年轻的声音，不模仿现实演员的声线。女人偏轻、带气声，情绪通过语速加快、呼吸变浅、尾音发颤表现，不哭腔。男人低沉、干涩、音量很轻，卡壳通过声门堵塞、气息消失和吞咽表现。保留吸气、吞咽、衣料摩擦、窗外细雨声和远处模糊的人声。不要背景音乐和旁白。

【禁止项】不要字幕、文字、水印和Logo。不要模仿现实演员面孔，不要引用电影名称。男人不要哭、不要红眼、不要悲伤脸、不要大幅摇头、不要用力挥手。女人在镜头三之前不流泪，不抽泣，不撒娇。不要整齐的轮流发言，不要补全破折号后的句子。不要拥抱、牵手、亲吻或表白，两人始终隔着桌子。不要面孔漂移、服装变化、手指畸形、口型错位、视线漂移或眼泪突然出现。

核心要求：她越接近那个问题，他的话越碎。观众应该从他说不出口的“I”和那句“Bring a coat”里，听懂他其实在说别走；也应该从她那一声“Okay”里，看到她决定不再问了。
```

---

## C · MiniMax 官方格式 · 中文台词

```
integrated_multimodal_description: [Shot 1] Live-action, cinematic, naturalistic indie drama with a slight 1990s Hong Kong film tone, fine 35mm film grain, 24fps. Late night, light rain. A tiny bar, a window booth: a young Chinese woman, Lin Xia (S1), sits on the left and a young Chinese man, Zhou Yu (S2), sits on the right, facing each other across a small old wooden table with two brown beer bottles. One tungsten pendant lamp above casts warm amber light on their faces; behind them, out-of-focus crimson and teal neon bokeh through the window, no readable text. Real skin texture, no beauty filter. Lin Xia, 23, pretty but real, dark-brown collarbone-length hair with light curtain bangs, small silver hoops in both ears, cream mohair cropped cardigan. Zhou Yu, 24, handsome but real, no glasses, black fluffy textured crop, a small black stud in his left ear only, faded navy denim jacket. 50mm medium two-shot, eye level, static camera with only a slight handheld breath, one continuous take with no cuts inside this shot. Both act at the same time, not in turns: whoever listens keeps reacting with breath, blinks, fingers and eyes. Lin Xia leans forward a few centimeters, inner brows rising, lower lids tightening with held-back tears, holding her bottle with both hands, and speaks faster and faster, afraid she will lose her nerve if she stops. Lin Xia (S1), a light, breathy young female voice, says: <d>[Chinese] 你要是让我留下，我——</d> While she is still on the second half of the line, Zhou Yu already takes a small breath and his lips part. He cuts in over her last word, their voices overlapping for about 0.2 seconds; her voice is covered and fades naturally, her lips frozen mid-word. Zhou Yu (S2), a low, dry, very quiet young male voice, almost begging rather than cold, says: <d>[Chinese] 别问。</d> At the same moment his right hand leaves the bottle and rises above the table, palm loosely toward her, hovering, a powerless plea rather than a command. Her fingers tighten on her bottle. She takes a breath and tries again, but stops herself after two syllables. Lin Xia (S1) says in a breathy whisper: <d>[Chinese] 可是——</d> His hand still hovers; his eyes drop to the table.
[Shot 2] At 00:04.400, the camera cuts to an 85mm over-the-shoulder close-up of Zhou Yu, with Lin Xia's dark-brown hair and cream cardigan shoulder blurred in the left foreground; one continuous take. He looks down and tries to speak; his lips open but the sound dies in his throat. Zhou Yu (S2) says in a near whisper: <d>[Chinese] 我—</d> In the foreground Lin Xia leans in slightly, waiting. He takes a shallow breath that breaks off halfway and tries again, almost only a mouth shape, his Adam's apple moving, then swallows hard. Zhou Yu (S2) says, nearly silent: <d>[Chinese] 我……</d> In the foreground she holds her breath. Then he finally manages one complete sentence, calm and gentle, because it is about caring for her, not about himself; the first half slightly quicker, the second half slower and lower; on the last words he glances up at her for less than half a second and looks away. Zhou Yu (S2) says: <d>[Chinese] ……那边冬天冷，多带件外套。</d> As he speaks, her shoulders in the foreground slowly drop. His hovering right hand loses its strength and sinks back beside the bottle. His eyes stay dry the whole time, no tears, no crying face, only a faint crease between his brows.
[Shot 3] At 00:07.800, the camera cuts to an 85mm close-up of Lin Xia, closer than before, with only a sliver of his blurred denim jacket at the right edge; one continuous take. She is struck by his words and pauses for half a second, pressing her lips together, inner brows still raised. Then the corners of her mouth slowly force a smile while her eyes do not smile. Lin Xia (S1) says lightly, her voice trembling: <d>[Chinese] 好。我多带件外套。</d> On the last words a single tear slips from the corner of her eye and runs down her cheek; she does not wipe it. This is the first and only tear in the video. She keeps looking at him, lips slightly parted, eyes wet, and the video ends.

overall_soundscape: Light rain patters outside the window while muffled chatter drifts from the back of the bar. Small human sounds stay clearly audible: breaths, a failed inhale, a hard swallow, the rustle of clothing.

non_diegetic_music: N/A
```

---

## D · MiniMax 官方格式 · 英文台词

```
integrated_multimodal_description: [Shot 1] Live-action, cinematic, naturalistic indie drama with a slight 1990s Hong Kong film tone, fine 35mm film grain, 24fps. Late night, light rain. A tiny bar, a window booth: a young East Asian woman (S1) sits on the left and a young East Asian man (S2) sits on the right, facing each other across a small old wooden table with two brown beer bottles. One tungsten pendant lamp above casts warm amber light on their faces; behind them, out-of-focus crimson and teal neon bokeh through the window, no readable text. Real skin texture, no beauty filter. The woman, 23, pretty but real, dark-brown collarbone-length hair with light curtain bangs, small silver hoops in both ears, cream mohair cropped cardigan. The man, 24, handsome but real, no glasses, black fluffy textured crop, a small black stud in his left ear only, faded navy denim jacket. She is moving to another city tomorrow morning; he has loved her for four years but believes he has no right to ask her to stay. 50mm medium two-shot, eye level, static camera with only a slight handheld breath, one continuous take with no cuts inside this shot. Both act at the same time, not in turns: whoever listens keeps reacting with breath, blinks, fingers and eyes. The woman leans forward a few centimeters, inner brows rising, lower lids tightening with held-back tears, holding her bottle with both hands, and speaks faster and faster. The woman (S1), a light, breathy young female voice, says: <d>[English] If you asked me to stay, I'd—</d> As she reaches the word stay, he already takes a small breath and his lips part. He cuts in over her last word, their voices overlapping for about 0.2 seconds; her voice is covered and fades naturally, her lips frozen mid-word. The man (S2), a low, dry, very quiet young male voice, almost begging rather than cold, says: <d>[English] Don't.</d> At the same moment his right hand leaves the bottle and rises above the table, palm loosely toward her, hovering, a powerless plea rather than a command. Her fingers tighten on her bottle. She takes a breath and tries again, but stops herself after one word. The woman (S1) says in a breathy whisper: <d>[English] But—</d> His hand still hovers; his eyes drop to the table.
[Shot 2] At 00:04.400, the camera cuts to an 85mm over-the-shoulder close-up of the man, with her dark-brown hair and cream cardigan shoulder blurred in the left foreground; one continuous take. He looks down and tries to speak; his lips open but the sound dies in his throat. The man (S2) says in a near whisper: <d>[English] I—</d> In the foreground she leans in slightly, waiting. He takes a shallow breath that breaks off halfway and tries again, almost only a mouth shape, his Adam's apple moving, then swallows hard. The man (S2) says, nearly silent: <d>[English] I...</d> In the foreground she holds her breath. Then he finally manages one complete sentence, calm and gentle, because it is about caring for her, not about himself; the first half slightly quicker, the second half slower and lower; on the word coat he glances up at her for less than half a second and looks away. The man (S2) says: <d>[English] ...It gets cold up there. Bring a coat.</d> As he speaks, her shoulders in the foreground slowly drop. His hovering right hand loses its strength and sinks back beside the bottle. His eyes stay dry the whole time, no tears, no crying face, only a faint crease between his brows.
[Shot 3] At 00:07.800, the camera cuts to an 85mm close-up of the woman, closer than before, with only a sliver of his blurred denim jacket at the right edge; one continuous take. She is struck by his words and pauses for half a second, pressing her lips together, inner brows still raised. Then the corners of her mouth slowly force a smile while her eyes do not smile. The woman (S1) says lightly, her voice trembling: <d>[English] Okay. I'll bring a coat.</d> On the word coat a single tear slips from the corner of her eye and runs down her cheek; she does not wipe it. This is the first and only tear in the video. She keeps looking at him, lips slightly parted, eyes wet, and the video ends.

overall_soundscape: Light rain patters outside the window while muffled chatter drifts from the back of the bar. Natural American English dialogue; small human sounds stay clearly audible: breaths, a failed inhale, a hard swallow, the rustle of clothing.

non_diegetic_music: N/A
```

---

## E · Foyege 格式 · 中文台词（与 B 同构）

> 用户要求：中文台词，但用 B 的格式（台词单独一行、用引号括起来，说明里可以点名某个字）。防串词：台词只用英文双引号 ""，说明里点名的字一律用直角引号「」，开头【台词规则】写明两者的区别。

```
【台词规则】只有单独占一行、用英文双引号 "" 括起来的文字是角色说出口的台词，必须由前一行写明的那个人一字不差地说出，不增不减。说明文字里用直角引号「」标出的字，只是在指代台词里的某个字，绝对不要念出来。其他所有文字都是表演和画面说明，任何人都不能念出来。全片只有7句台词。女人是女声，男人是男声。

【全局设定】10秒，24fps，轻微35mm胶片颗粒，真人实拍，华语都市文艺片的自然主义表演风格，带一点90年代港片的色调。深夜，下着细雨，一家很小的酒馆靠窗的双人卡座，两人隔着旧木小桌面对面坐着，桌上两瓶棕色啤酒。头顶一盏钨丝吊灯，琥珀色暖光照亮两人的脸；身后窗外是虚焦的猩红色和青绿色霓虹光斑，没有可读文字。保留皮肤纹理、泪光和发丝，不美颜、不磨皮。女人始终在左，男人在右，视线准确。全片只有两次硬切；每个镜头内部是连续不断的长镜头，机位近乎固定，镜头内部绝不切换。

【人物与表演】女人：23岁中国女性，原创面孔，长相好看但真实；深棕色锁骨发、轻薄八字刘海，双耳小银圈耳环，奶油白马海毛短开衫。她明早就要去外地工作，今晚终于鼓起勇气问他。她不是撒娇，也不是责备，是怕自己一停下就没勇气说完，所以越说越快。
男人：24岁中国男性，原创面孔，长相好看但真实，不戴眼镜；黑色蓬松纹理碎盖，左耳黑色小耳钉，深蓝色做旧牛仔夹克。他喜欢了她四年，但知道自己给不了她留下的理由，所以不让她把问题问完。他不是冷淡，声线低、干、音量小，像一口气堵在喉咙里；眼神偶尔靠近她，又在接触前后落到酒瓶或桌面上。

【表演控制原则】男人打断女人，是因为听见「留下」就知道她下一句是她会为他留下，问出口他就必须回答。他打断时右手离开酒瓶，抬到桌面上方，掌心松弛地朝向她，悬停，不是命令，是无力地请她别说下去；说完最后那句完整的话后，手失去力气，慢慢落回瓶旁。他想说真话时卡在「我」字上：先形成口型，再出现无声的气流或失败的吸气，喉结轻动，然后吞咽，把句子换成照顾她的话。只有在照顾她的时候，他的话才说得完整。
女人双手握着自己的酒瓶，被打断时手指收紧；眉毛内侧逐渐上扬，下眼睑逐渐绷紧积泪；身体只轻微前倾。她听懂他那句照顾的话就是答案，于是放弃，用一个笑答应下来。
男演员保持低强度AU1、AU4、AU7、AU15、AU23，不要形成明显哭脸。
女演员随情绪逐渐加强AU1、AU4、AU7、AU15、AU17、AU25，但不能从第一秒开始哭。

【抢话与并行表演规则】破折号「——」表示台词没说完就被打断。声音重叠0.15—0.35秒；被抢的人在被盖过的那一刻还在说最后一个字，然后才停下；抢话的人在对方说到后半句时就已经吸气、嘴唇微张。两个人同时在演，不是轮流演：听的人一直有反应，不能定住等自己的台词。不要整齐的一人一句，不得补全没说完的句子。男人的两次「我」必须不同：第一次接近耳语；第二次之前有一次浅而失败的吸气，几乎只剩口型。是声门被堵住，不是结巴，不是喜剧口吃。

【连续性】男人的眼睛不红、不湿、不落泪。女人的泪水逐步积聚，直到镜头三才有一滴自然滑落，之前没有泪痕。光向、霓虹颜色、景深和白平衡连续。切镜只改变景别，不改变坐位和手的前后状态。

【镜头一 | 0.00—4.40秒】
50mm中近景双人构图，平视侧拍，女人在左，男人在右。
0.00—2.40秒：
女人身体前倾几厘米，眉毛内侧抬起，下眼睑开始积泪，越说越快：
"你要是让我留下，我——"
「留下」带着恳求，最后的「我」刚出口就被打断。她说到「留下」时，男人已经先吸了一口气，嘴唇微张。
2.20—3.00秒：
男人压在她的「我」字上抢入，声音重叠约0.2秒，低、轻，几乎是在求她：
"别问。"
同时他的右手离开酒瓶，抬到桌面上方，掌心朝向她，悬停。女人的声音被盖过，嘴唇停在没说完的口型上，握瓶的手指收紧。
3.00—4.40秒：
女人吸了一口气，想再开口：
"可是——"
只说出两个字就自己停下。男人的手仍悬在半空，目光落在桌面上。
硬切到男人近景。

【镜头二 | 4.40—7.80秒】
85mm男人越肩近景，女人的深棕色头发和奶油白开衫的肩膀是左侧虚化前景。
4.40—5.20秒：
男人低头，第一次尝试：
"我—"
接近耳语，嘴唇张开，声音消失在喉咙里。同时前景的女人身体微微前倾，在等他说下去。
5.20—6.00秒：
他浅浅吸了一口气，吸到一半就断了，第二次尝试：
"我……"
几乎只剩口型，喉结轻动，完成一次吞咽。同时前景的女人屏住了呼吸。
6.00—7.80秒：
他终于说出一句完整的话，平静、温和：
"……那边冬天冷，多带件外套。"
前半句稍快；后半句更慢、更低；说到「外套」时抬眼看了她一下，不到半秒就移开。他说话的同时，前景女人的肩膀慢慢松了下来。说完，悬着的右手失去力气，落回瓶旁。
硬切到女人近景。

【镜头三 | 7.80—10.00秒】
85mm女人近景，男人只剩画面右边缘一小块虚化的牛仔夹克。
7.80—8.30秒：
女人被这句话击中，停顿约0.5秒，嘴唇先抿紧，眉毛内侧保持上扬。
8.30—9.60秒：
她的嘴角慢慢挤出一个笑，眼睛没有笑：
"好。我多带件外套。"
「好」很短；后半句像在重复他的话，又像在答应别的事。说到「外套」时，一滴泪从眼角自然滑落，她没有去擦。
9.60—10.00秒：
她看着他，嘴唇微张，眼睛湿润，直接结束。

【声音设计】原生生成自然的普通话对白，年轻的声音，不模仿现实演员的声线。女人偏轻、带气声，情绪通过语速加快、呼吸变浅、尾音发颤表现，不哭腔。男人低沉、干涩、音量很轻，卡壳通过声门堵塞、气息消失和吞咽表现。保留吸气、吞咽、衣料摩擦、窗外细雨声和远处模糊的人声。不要背景音乐和旁白。

【禁止项】不要字幕、文字、水印和Logo。不要模仿现实演员面孔，不要引用电影名称。不要念出任何表演说明或「」里的字，不要说出7句台词以外的任何话，不要让一个人说另一个人的台词。男人不要哭、不要红眼、不要悲伤脸、不要大幅摇头、不要用力挥手。女人在镜头三之前不流泪，不抽泣，不撒娇。不要整齐的轮流发言，不要补全破折号后的句子。不要拥抱、牵手、亲吻或表白，两人始终隔着桌子。不要面孔漂移、服装变化、手指畸形、口型错位、视线漂移或眼泪突然出现。

核心要求：她越接近那个问题，他的话越碎。观众应该从他说不出口的「我」和那句让她多带外套的话里，听懂他其实在说别走；也应该从她那一声「好」里，看到她决定不再问了。
```

---

## 试的时候怎么看

| 对比 | 如果后者明显更好，说明 |
|---|---|
| A vs B | 中文台词是主要瓶颈；中文戏可考虑先做台词音频再驱动视频 |
| A vs C | H3 更吃官方格式（英文描述 + 三字段） |
| B vs D | 同上，在英文台词条件下 |

眼泪仍是概率事件。想锁定：用 MiniMax 的首尾帧模式，尾帧给一张“泪已滑到脸颊”的林夏近景。
