#!/bin/sh
# MS 3D Printing · workspace setup · © 2026 Malcolm Syme · mcsyme11@gmail.com
# Run once in every new clone:   sh dev/setup-workspace.sh
# Switches on the commit check and reports the tools the checks and the gallery need (reported, not installed).
set -e
R=$(cd "$(dirname "$0")/.." && pwd)
git -C "$R" config core.hooksPath .githooks && echo "commit check on (.githooks); read the rules: sh dev/read-rules.sh"
command -v python3 >/dev/null || echo "missing: python3"
python3 -c "import numpy, PIL" 2>/dev/null || echo "missing for the gallery check: numpy and Pillow (pip install numpy pillow)"
echo "Ready. Checks: python3 dev/check_wording.py   and   python3 dev/gallery/build_gallery.py --check"
