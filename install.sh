#!/usr/bin/env bash
# Link the pipeline skills and their helpers into ~/.claude/skills so every Claude Code session loads them.
# Safe to re-run: existing symlinks are replaced; real folders are left alone unless --force (then backed up).
set -euo pipefail
repo="$(cd "$(dirname "$0")" && pwd)"
dest="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"
force="${1:-}"
mkdir -p "$dest"
for dir in "$repo"/skills/*/ "$repo"/vendor/*/; do
  name="$(basename "$dir")"; target="$dest/$name"
  if [ -L "$target" ]; then rm "$target"
  elif [ -e "$target" ]; then
    if [ "$force" = "--force" ]; then mv "$target" "$target.bak.$(date +%s)"; else echo "skip $name: a real folder exists (use --force to back it up and link)"; continue; fi
  fi
  ln -s "${dir%/}" "$target" && echo "linked $name"
done
echo "Done. Call a stage by name, for example /agency-business-analyst"
