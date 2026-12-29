#!/usr/bin/env python3
import io, re, glob, json

def plain_map(html):
    out = []; idx = []; i = 0; n = len(html)
    while i < n:
        if html[i] == '<':
            j = html.find('>', i)
            if j == -1: break
            i = j + 1; continue
        out.append(html[i]); idx.append(i); i += 1
    return ''.join(out), idx

rows = []
for line in io.open('/downloads/legal-meaning-notes.md', encoding='utf-8'):
    if line.startswith('|') and line.count('|') >= 6:
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) >= 5 and cells[0].isdigit():
            rows.append(cells[:5])
byid = {r[0]: r for r in rows}
rep = json.load(io.open('/tmp/semantic-report.json', encoding='utf-8'))
applied = 0; failed = 0; out = []
cache = {}
for rid, f, kind, detail in rep:
    if kind != 'candidate': continue
    r = byid[rid]
    html = cache.get(f) or io.open(f, encoding='utf-8', errors='surrogateescape').read()
    plain, idx = plain_map(html)
    sent = detail
    p = plain.find(sent)
    if p < 0:
        failed += 1; out.append([rid, f, 'failed', 'sentence-not-found']); continue
    hs = idx[p]; he = idx[p + len(sent) - 1] + 1
    prop = r[4]
    new = '' if 'تُحذف' in prop else prop
    html = html[:hs] + new + html[he:]
    cache[f] = html; applied += 1
    out.append([rid, f, 'applied', prop[:60]])
for f, s in cache.items():
    io.open(f, 'w', encoding='utf-8', errors='surrogateescape').write(s)
io.open('/tmp/semantic-applied.json', 'w', encoding='utf-8').write(json.dumps(out, ensure_ascii=False, indent=1))
print('applied', applied, 'failed', failed, 'files', len(cache))
