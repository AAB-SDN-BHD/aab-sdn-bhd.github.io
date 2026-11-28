#!/bin/bash
# Build the page with a fresh build id, commit and push. Usage: tools/publish.sh "what changed"
set -euo pipefail
cd "$(dirname "$0")/.."
python3 tools/build_page.py
git add -A
git commit -qm "${1:-Update card}"
git push -q origin main
echo "Pushed. Live in ~1 min; old copies refresh themselves on next open."
