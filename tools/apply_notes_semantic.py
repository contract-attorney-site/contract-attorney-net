#!/usr/bin/env python3
"""مطابقة بالمعنى: يطابق جملة الملاحظة بأقرب جملة في المقال بنسبة كلمات مشتركة عالية وفريدة."""
import io, re, glob, json, sys

STOP = set('من في على عن إلى مع أن إن ما لا هل ثم أو و التي الذي هذا هذه ذلك كما بين عند قد كان يكون هو هي هم كل بعض غير بعد قبل حتى إذا لكن'.split())

def toks(t):
    t = re.sub(r'[^\w\u0600-\u06FF ]+', ' ', t)
    return [w for w in t.split() if len(w) > 2 and w not in STOP]

def sentences(plain):
    parts = re.split(r'(?<=[.!؟:؛])\s+', plain)
    return [p.strip() for p in parts if len(p.strip()) > 25]

def plain_of(html):
    return re.sub(r'<[^>]+>', ' ', html)

def main():
    rows = []
    for line in io.open('/downloads/legal-meaning-notes.md', encoding='utf-8'):
        if line.startswith('|') and line.count('|') >= 6:
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            if len(cells) >= 5 and cells[0].isdigit():
                rows.append(cells[:5])
    titles = {}
    for f in glob.glob('articles/*.html'):
        s = io.open(f, encoding='utf-8', errors='surrogateescape').read()
        for m in (re.search(r'<title>([^<]*)', s), re.search(r'<h1[^>]*>([^<]*)', s)):
            if m:
                k = re.sub(r'\s+', ' ', m.group(1).split('—')[0]).strip()
                titles.setdefault(k, f)
    report = []
    applied = 0
    for r in rows:
        typ = r[2]
        if any(k in typ for k in ('نظام محلي', 'عنوان الصفحة', 'إشارة إلى دولة', 'رقم مادة محلية')):
            continue
        f = titles.get(re.sub(r'\s+', ' ', r[1]).strip())
        if not f:
            continue
        html = io.open(f, encoding='utf-8', errors='surrogateescape').read()
        plain = plain_of(html)
        if r[3] in plain:      # already applied verbatim
            continue
        nt = set(toks(r[3]))
        if len(nt) < 4:
            report.append([r[0], f, 'skipped', 'too-short']); continue
        scored = []
        for s in sentences(plain):
            st = set(toks(s))
            if not st: continue
            ov = len(nt & st) / len(nt)
            scored.append((ov, s))
        scored.sort(reverse=True)
        if not scored:
            report.append([r[0], f, 'skipped', 'no-sentences']); continue
        best, second = scored[0], (scored[1] if len(scored) > 1 else (0, ''))
        if best[0] < 0.8:
            report.append([r[0], f, 'skipped', 'weak-%.2f' % best[0]]); continue
        if second[0] > best[0] - 0.1:
            report.append([r[0], f, 'skipped', 'ambiguous']); continue
        report.append([r[0], f, 'candidate', best[1][:80]])
    io.open('/tmp/semantic-report.json', 'w', encoding='utf-8').write(json.dumps(report, ensure_ascii=False, indent=1))
    from collections import Counter
    print(Counter(x[2] if x[2] != 'skipped' else 'skipped:' + x[3].split('-')[0] for x in report))

if __name__ == '__main__':
    main()
