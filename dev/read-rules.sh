#!/bin/sh
# MS 3D Printing · read the rules · © 2026 Malcolm Syme · mcsyme11@gmail.com
# Shows CLAUDE.md (the standing rules) and notes which version was read. The commit check (.githooks/pre-commit)
# refuses a commit while CLAUDE.md has changed since it was last read here, so each chat works to the current rules,
# including ones the other chat added since. Run after every git pull:   sh dev/read-rules.sh
set -e
R=$(cd "$(dirname "$0")/.." && pwd)
cat "$R/CLAUDE.md"
G=$(git -C "$R" rev-parse --git-dir)
case "$G" in /*) ;; *) G="$R/$G" ;; esac
sha256sum "$R/CLAUDE.md" | cut -d' ' -f1 > "$G/rules-read"
echo
echo "== CLAUDE.md read (version $(cut -c1-12 "$G/rules-read")). Follow it as it stands now. =="
