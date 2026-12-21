#!/usr/bin/env bash
set -euo pipefail

SKILL_NAME="douyin-finance-copywriter"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

TARGETS=(
  "$HOME/.agents/skills/$SKILL_NAME"
  "$HOME/.codex/skills/$SKILL_NAME"
  "$HOME/.gemini/config/skills/$SKILL_NAME"
)

echo "Installing skill '$SKILL_NAME' from: $SCRIPT_DIR"

for target in "${TARGETS[@]}"; do
  mkdir -p "$(dirname "$target")"
  if [ "$target" = "$SCRIPT_DIR" ]; then
    echo "  [keep]   $target (source repository)"
    continue
  fi
  if [ -L "$target" ]; then
    rm "$target"
  elif [ -e "$target" ]; then
    echo "  [skip]   $target already exists and is not a symlink (remove manually if you want to link)"
    continue
  fi
  ln -s "$SCRIPT_DIR" "$target"
  echo "  [linked] $target -> $SCRIPT_DIR"
done

echo ""
echo "Done! Both Codex and Antigravity can now discover '$SKILL_NAME'."
