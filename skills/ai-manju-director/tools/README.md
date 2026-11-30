# tools · 后期与量化脚本

依赖：`pip install pillow numpy`。所有脚本输出 JPG，不覆盖原图。

| 脚本 | 做什么 | 用法 |
|---|---|---|
| `look_measure.py` | 量暗部、中值、锐度、高光冷暖，和参考图对比 | `python3 look_measure.py 参考图 图1 图2` |
| `glow_pipeline.py` | **雾型泛光一键后期**：轻黑柔 → 照参考图调色并抬暗部 → 颗粒 | `python3 glow_pipeline.py 参考图 图1 [--bloom 0.35 --mist 0.1 --strength 0.85]` |
| `promist.py` | 只模拟黑柔滤镜（高光扩散＋薄雾＋偏冷） | `python3 promist.py 图 输出前缀` → `_weak/_mid/_strong` |
| `glow_cg.py` | **发光型泛光**：只让亮部外溢＋轻柔焦，黑位不动 | `python3 glow_cg.py 图 [--bloom 0.35 --soft 0.35]` |
| `film_post.py` | 照参考图反推 LUT（逐通道直方图匹配）＋柔化＋辉光＋颗粒 | `python3 film_post.py 参考图 图1 图2`；已经很亮的图在代码里用 `strength=0.7` |

怎么选，见 [references/15-light-texture-glow.md](../references/15-light-texture-glow.md)。
- `hk_dream.py`：港风梦幻微泛光（高光外溢 + 红橙光晕 + 暖绿抬黑 + 分离色调 + 颗粒），见 ref 11 §11b。
