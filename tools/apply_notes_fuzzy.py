#!/usr/bin/env python3
"""يطبّق ملاحظات كلود بمطابقة بعد التطبيع (فريدة فقط)."""
import io, re, glob, sys, unicodedata

DIAC = re.compile(r'[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]')
PUNCT = re.compile(r'[«»"' + "'" + r'،؛:؟.,!()\[\]{}<>/\\|—–\-_*#@%^&+=~`]')

def norm(t):
    t = DIAC.sub('', t)
    t = t.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ٱ','ا')
    t = t.replace('ى','ي').replace('ة','ه')
    t = PUNCT.sub(' ', t)
    t = re.sub(r'\s+', ' ', t)
    return t.strip()

def plain_map(html):
    """نص عادي + خريطة فهرس كل حرف إلى موضعه في HTML"""
    out = []; idx = []
    i = 0; n = len(html)
    while i < n:
        if html[i] == '<':
            j = html.find('>', i)
            if j == -1: break
            i = j + 1
            continue
        out.append(html[i]); idx.append(i); i += 1
    return ''.join(out), idx

def build_norm_map(plain):
    chars = []; pos = []
    for k, ch in enumerate(plain):
        nch = norm(ch) if ch not in ' ' else ' '
        if ch == ' ':
            chars.append(' '); pos.append(k)
        else:
            c = DIAC.sub('', ch)
            c = c.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ٱ','ا').replace('ى','ي').replace('ة','ه')
            if PUNCT.match(c):
                chars.append(' '); pos.append(k)
            else:
                chars.append(c); pos.append(k)
    s = ''.join(chars)
    s = re.sub(r' +', ' ', s)
    return s, pos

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
    cache = {}
    applied = deleted = ambig = nomatch = 0
    files = set()
    for r in rows:
        typ = r[2]
        if any(k in typ for k in ('نظام محلي','عنوان الصفحة','إشارة إلى دولة','رقم مادة محلية')):
            continue
        f = titles.get(re.sub(r'\s+',' ',r[1]).strip())
        if not f: continue
        html = cache.get(f) or io.open(f, encoding='utf-8', errors='surrogateescape').read()
        plain, idx = plain_map(html)
        nplain, pos = build_norm_map(plain)
        target = norm(r[3])
        if len(target) < 20: continue
        hits = [m.start() for m in re.finditer(re.escape(target), nplain)]
        if len(hits) == 0: nomatch += 1; cache[f] = html; continue
        if len(hits) > 1: ambig += 1; cache[f] = html; continue
        st = pos[hits[0]]; en = pos[min(hits[0]+len(target)-1, len(pos)-1)] + 1
        hs = idx[st]; he = idx[en-1] + 1
        prop = r[4]
        if 'تُحذف' in prop:
            html = html[:hs] + html[he:]; deleted += 1
        else:
            html = html[:hs] + prop + html[he:]; applied += 1
        cache[f] = html; files.add(f)
    for f, s in cache.items():
        io.open(f, 'w', encoding='utf-8', errors='surrogateescape').write(s)
    print('applied', applied, 'deleted', deleted, 'ambiguous', ambig, 'nomatch', nomatch, 'files', len(files))

if __name__ == '__main__':
    main()
