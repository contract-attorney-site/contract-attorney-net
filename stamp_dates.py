#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يقرأ تاريخ آخر كوميت لكل صفحة من مستودع النشر ويكتب content/last_updated.json."""
import json
import os
import subprocess
import sys

repo = sys.argv[1] if len(sys.argv) > 1 else "/tmp/deploy"
out = {}
for root, _, files in os.walk(repo):
    if ".git" in root:
        continue
    for f in files:
        if not f.endswith(".html"):
            continue
        full = os.path.join(root, f)
        rel = os.path.relpath(full, repo)
        d = subprocess.run(["git", "-C", repo, "log", "-1", "--format=%cs", "--", rel],
                           capture_output=True, text=True).stdout.strip()
        if d:
            out[rel] = d
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "content", "last_updated.json")
with open(path, "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1, sort_keys=True)
print("stamped %d pages -> %s" % (len(out), path))
