#!/usr/bin/env bash
# Link the pipeline skills and their helpers into ~/.claude/skills so every Claude Code session loads them.
# Safe to re-run: existing symlinks are replaced; real folders are left alone unless --force (then backed up).
set -euo pipefail
repo="$(cd "$(dirname "$0")" && pwd)"
dest="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"
force="${1:-}"
mkdir -p "$dest"
for dir in "$repo"/skills/*/ "$repo"/vendor/*/; do
  [ -d "$dir" ] || continue
  name="$(basename "$dir")"; target="$dest/$name"
  if [ -L "$target" ]; then rm "$target"
  elif [ -e "$target" ]; then
    if [ "$force" = "--force" ]; then mv "$target" "$target.bak.$(date +%s)"; else echo "skip $name: a real folder exists (use --force to back it up and link)"; continue; fi
  fi
  ln -s "${dir%/}" "$target" && echo "linked $name"
done
# The developer and reviewer stages lean on superpowers skills. They are not vendored here, so warn when missing
# instead of letting test-first and evidence-before-claims drop out silently.
missing=""
for sp in brainstorming writing-plans test-driven-development subagent-driven-development verification-before-completion; do
  [ -e "$dest/superpowers-$sp" ] || [ -e "$dest/$sp" ] || \
    find "$HOME/.claude/plugins" -path "*superpowers*/skills/$sp" -maxdepth 8 2>/dev/null | grep -q . || missing="$missing $sp"
done
[ -z "$missing" ] || echo "WARNING: superpowers skills not found:$missing. Install superpowers (https://github.com/obra/superpowers) or the developer and reviewer stages lose test-first and evidence-before-claims."
echo "Done. Call a stage by name, for example /agency-business-analyst"
