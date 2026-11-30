# yidu-read（《已读》AI 漫剧项目）+ ai-manju-director 技能

本仓库 = 项目资产 + 生产技能，供 AI 漫剧生产对话使用。

## 结构

```
projects/yidu-read/        # 项目全部资产（剧本、风格、角色、场景、道具、分镜、视频提示词）
  HANDOFF.md               # ★ 先读：当前生产状态和已知坑（2026-10-27）
  README.md                # 项目里程碑记录
  continuity_log.md        # 连续性日志
  00_brief/                # 立项、剧本分段、方案
  01_style/                # 风格圣经
  02_characters/           # 角色设定板（苏念 C01 V02 为当前形象）
  03_scenes/               # 场景资产（E01 公寓最新主图+终版四宫格）
  04_props/                # 道具
  05_storyboard/           # 分镜（导演设计、帧图、提示词）
  06_video_prompts/        # 各段视频提示词（SEG01–05）
skills/ai-manju-director/  # AI 漫剧导演全流程技能（SKILL.md + references + templates + tools + examples）
```

## 新对话快速开始

1. 把本仓库克隆/上传到工作区
2. 读 `projects/yidu-read/HANDOFF.md`（当前在重做视频开头 E01 场景的分镜）
3. 技能用法见 `skills/ai-manju-director/SKILL.md`
