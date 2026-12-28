#!/usr/bin/env bash
# نشر: بوابة → كوميت → push → IndexNow للروابط المتغيّرة فقط
set -e
cd "$(dirname "$0")/.."
python3 tools/gate.py | tail -2
git add -A
git -c user.email=bot@local -c user.name=bot commit -qm "${1:-نشر}"
TOKEN=$(cat /home/sandbox/.vault/github-pat-write-66f6b9/password)
git push -q "https://x-access-token:$TOKEN@github.com/contract-attorney-site/contract-attorney-net.git" HEAD:main
echo "pushed: $(git log --oneline -1)"
sleep 85
python3 tools/indexnow_submit.py --since HEAD~1
