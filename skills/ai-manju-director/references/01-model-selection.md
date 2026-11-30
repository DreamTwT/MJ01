# 01 · 模型选型（截至2026年10月）

> ⚠️ 模型迭代以月计。下表综合官方发布与第三方评测整理，**各平台（官方API、fal、OpenRouter、即梦、海螺等）的上限与价格口径可能不同，生成前以当次官方文档为准**。第三方评测说法有冲突的地方，表中标注“口径不一”。

---

## 1. 选型总原则

1. **先选视频模型，再选图像模型**。视频模型能吃几张参考图、吃不吃参考视频，决定资产该怎么做。
2. **一个项目只用一个主视频模型**。不同模型的画风、运动质感、声音风格差异很大，混用会导致段与段之间“换了一部片”。只在专项镜头（如超大场面）借用第二模型，并在后期统一调色。
3. **图像模型按任务分工**：角色设定（一致性强）≠ 场景（构图与光线）≠ 风格化（美术感）。可以混用，但同一类资产固定一个模型。
4. **低清测试、高清定稿**：任何视频模型都先用低档位抽卡验证动作和构图。

---

## 2. 视频模型

### 2.1 主推：MiniMax H3（海螺 Hailuo 3.0）

| 项目 | 规格（官方/主流平台披露） |
|---|---|
| 发布 | 2026-07-31 正式上线（WAIC 2026预览），已宣布开放权重 |
| 时长 / 帧率 | 4–15秒（部分平台5–15秒），24fps |
| 分辨率 | 768p 与 2K（默认2K）；另有 H3 Max（480P/768P） |
| 画幅 | 21:9、16:9、4:3、1:1、3:4、9:16 |
| 声音 | 每次生成都带原生立体声：对白、环境、音效同一次生成，带口型同步 |
| 参考输入 | 最多9图＋3视频＋3音频，**合计≤12个文件**；参考视频/音频每段2–15秒、总计≤15秒；音频不能单独上传，须配图或视频 |
| 模式 | 文生视频、首尾帧（FL2VA）、多参考生成（Ref2VA）、指令式视频编辑 |
| 提示词 | ≤7000字符 |
| 原生多镜头 | 支持，一次生成内可剪辑多个镜头 |
| 价格参考 | 官方2K约$0.13/秒（15秒约$1.95）；前5张参考图免费，之后$0.04/张；768p档为内测 |

来源：[MiniMax官方博客](https://www.minimax.io/blog/minimax-h3)、[MarkTechPost](https://www.marktechpost.com/2026/08/01/minimax-releases-minimax-h3-an-omni-modal-video-model-that-generates-15-second-2k-clips-with-native-stereo-audio/)、[Digital Applied价格测算](https://www.digitalapplied.com/blog/minimax-h3-video-model-launch-2k-native-audio)、[Molyin H3指南](https://molyin.com/guide/minimax-h3)。

**H3 适合 AI 漫剧的理由**：15秒一次成片＋原生多镜头切换（3–4镜叙事一次出）＋9张参考图（2个角色＋道具＋场景＋风格帧都放得下）＋原生对白口型＋参考视频做动作迁移（打斗戏可以先自己拍一段动作预演）。

**H3 提示词要点**（详见05）：
- 参考文件按类型和上传顺序称呼：`Image 1 / 图像1`、`Video 1`、`Audio 1`，每个文件写明唯一用途。
- 多镜头：`[Shot 1]` 开场不写时间，之后每镜写 `[Shot N] At 00:04.000`，时间严格递增且在总时长内。
- 对白：`(S1)` 标说话人，台词包在 `<d>[Chinese]……</d>` 内逐字保留；画外音写“says in an off-screen voiceover”并注明画面人物嘴唇闭合。
- 首尾帧模式**不会自己加剪辑**，适合一镜到底的动作延续。
- 进阶原生三字段：`integrated_multimodal_description`（时间线）/ `overall_soundscape`（环境与动作声）/ `non_diegetic_music`（配乐，无则写N/A）。

### 2.2 备选视频模型对比

| 模型 | 厂商 | 单次时长 | 参考能力 | 强项 | 注意 |
|---|---|---|---|---|---|
| **Seedance 2.0** | 字节 | ~15秒 | 9图＋3视频＋3音频（12文件） | 多模态参考、角色一致性、动作与特效 | 部分平台对真人肖像有拦截 |
| **Seedance 2.5** | 字节 | 最长约30秒 | 参考上限大幅提高（各平台口径不一：30图+10视频+10音频 / 最多50个参考） | 长镜头、多镜头叙事、动作VFX | 美国地区不可用（BytePlus） |
| **Kling 3.x / Omni** | 快手 | 15秒（可拼接延长） | 主体元素＋风格参考（数量口径不一） | 运动质感、4K/60fps、单次多镜头 | 参考图数量少于H3/Seedance |
| **Veo 3.1** | Google | 8秒（可延长） | 1–3张“素材”参考 | 电影级光影、天气、大场面 | 单次短；人脸近景偏软 |
| **Wan 3.0** | 阿里 | 最长约30秒 | 约20个参考 | 性价比、长单镜 | 风格化动画需多测 |
| ~~Sora 2~~ | OpenAI | — | — | — | **App已于2026-04-26、API于2026-09-24停止服务，不再选用** |

来源：[Higgsfield 10模型实测（2026-10）](https://higgsfield.ai/blog/5-Best-AI-Video-Models-2026-Tested-Compared)、[Pinggy对比（2026-10）](https://pinggy.io/blog/best_video_generation_ai_models/)、[WaveSpeed对比](https://wavespeed.ai/blog/posts/seedance-2-0-vs-kling-3-0-sora-2-veo-3-1-video-generation-comparison-2026/)、[Layer3Labs关于Sora停服](https://www.layer3labs.io/comparisons/seedance-vs-sora-vs-veo)、[Tech-Insider](https://tech-insider.org/best-ai-video-generator-2026/)。

### 2.3 按镜头任务选视频模型

| 镜头任务 | 首选 | 次选 | 理由 |
|---|---|---|---|
| 多角色＋道具＋场景同时锁定（漫剧主力） | H3 | Seedance 2.0/2.5 | 参考位多，能同时绑定所有资产 |
| 打斗/动作，有动作预演视频 | H3（参考视频取动作） | Seedance | 参考视频迁移动作 |
| 带对白的文戏（口型） | H3 | Kling 3.x | 原生对白＋口型 |
| 一镜到底、精确起止画面 | H3首尾帧 | Kling首尾帧 | 首尾帧模式不加剪辑 |
| 超大场面空镜、天气 | Veo 3.1 | Wan 3.0 | 全局光照与大气感 |
| 超过15秒的长单镜 | Seedance 2.5 / Wan 3.0 | 拼接 | 单次更长 |

---

## 3. 图像模型（做资产）

| 模型 | 强项 | 适合的资产 | 注意 |
|---|---|---|---|
| **Nano Banana 2 / 2.1 / Pro**（Gemini图像） | 多参考一致性（官方称最多保持5个角色、14个物体），对话式改图 | 角色转译、同角色换姿势/换场景、状态图 | 编辑能力强于纯生成；给每个角色起不同名字 |
| **GPT Image 2 / 2.5** | 指令遵循、精细编辑、插画质感 | 风格化角色设定板、道具、风格帧 | 编辑时容易被原图风格牵着走，转画风要加强风格描述或先做风格帧 |
| **Seedream 5.0**（Lite/Pro/V5） | 多参考融合（部分平台最多14张），风格化与商业设计 | 批量同风格资产、场景系列 | 全身图偶有“贴图感”，检查手和饰品 |
| **FLUX.2** | 结构化控制（身份/服装/姿势/环境分开参考），性价比 | 大批量变体、可控姿势 | 风格化需调词 |
| **Midjourney v7+** | 美术感、概念设计 | 早期风格探索、氛围图 | 一致性依赖角色参考，精确控制较弱 |
| **Qwen-Image 2.x** | 中文理解、开放生态 | 中文语义复杂的场景 | — |

来源：[Pixo图像模型对比](https://pixo.video/blog/best-ai-image-generators)、[Tech-Insider一致性实测](https://tech-insider.org/consistent-ai-character-generator-test-2026/)、[TinyTiny四模型一致性测试](https://tinytiny.tools/en/blog/how-to-make-consistent-ai-characters)、[8frame](https://www.8frame.co/blog/best-ai-image-generator-2026)、[Fuser：Nano Banana 2.1 vs GPT Image 2.5](https://fuser.studio/articles/nano-banana-vs-gpt-image)。

### 推荐组合

| 项目类型 | 角色设定 | 场景 | 风格帧/道具 | 视频 |
|---|---|---|---|---|
| 风格化动画漫剧（如绘画感3D） | GPT Image 2.5 或 Nano Banana 2.1（以风格帧为参考） | Seedream 5 / Nano Banana | GPT Image 2.5 | H3 |
| 写实短剧 | Nano Banana Pro | Nano Banana / Seedream | Nano Banana | H3 / Kling |
| 大批量日更 | Seedream V5（多参考） | Seedream | FLUX.2 | H3（768p）/ Seedance |

---

## 4. 声音

| 需求 | 方案 |
|---|---|
| 对白＋环境＋音效 | H3原生一次生成（推荐，口型同步最好） |
| 跨集固定声线 | 给H3一段该角色的参考音频（Audio N，只取音色与语气） |
| 对白重配/多语言 | 文本转语音（如MiniMax Speech系列）＋后期对口型 |
| 配乐 | 后期统一配；或用音乐模型生成后在剪辑里铺 |

---

## 5. 选型决策树

```
需要同时锁定 ≥3 个视觉资产（人+人+道具+场景）？
 ├─ 是 → H3（或 Seedance 2.0/2.5）
 └─ 否 → 需要对白口型？
          ├─ 是 → H3 / Kling 3.x
          └─ 否 → 需要大场面电影光影？ → Veo 3.1
                   需要 >15秒 长单镜？ → Seedance 2.5 / Wan 3.0
预算紧、量大？ → 768p 抽卡 + 2K 只出定稿；或 Wan 3.0
```
