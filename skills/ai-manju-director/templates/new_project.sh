#!/usr/bin/env bash
# 用法：bash new_project.sh <项目名>   在 ~/projects/ 下生成标准项目目录
set -euo pipefail
NAME="${1:?请提供项目名，例如 bash new_project.sh my-demo}"
ROOT="${PROJECTS_DIR:-$HOME/projects}/$NAME"
SK="$(cd "$(dirname "$0")" && pwd)/project-skeleton"
mkdir -p "$ROOT"/{00_brief,01_style/outputs,02_characters,03_scenes,04_props,05_storyboard,06_video_prompts,07_renders,08_post}
for f in README.md asset_registry.md continuity_log.md; do
  [ -f "$ROOT/$f" ] || sed "s/{{PROJECT}}/$NAME/g" "$SK/$f" > "$ROOT/$f"
done
[ -f "$ROOT/00_brief/brief.md" ] || cp "$SK/brief.md" "$ROOT/00_brief/brief.md"
[ -f "$ROOT/01_style/style_bible.md" ] || cp "$SK/style_bible.md" "$ROOT/01_style/style_bible.md"
echo "已创建：$ROOT"
