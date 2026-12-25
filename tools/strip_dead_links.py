# -*- coding: utf-8 -*-
"""تحويل أي <a href> بيشاور على ملف مش موجود إلى نصّه الداخلي (بدون لينك).

أمر المالك ٢٥ ديسمبر ٢٠٢٦: «صفر لينك مكسور على الموقع كله» بعد مسح صفحات الكتالوج.
السكربت بيمشي على كل صفحات HTML، بيحل كل href نسبي/مطلق، ولو الملف المستهدف
مش موجود بيشيل وسم <a> ويسيب النص. بيتجاهل اللي جوه <script> لأنه كود مش لينك.
تشغيله أكتر من مرة آمن.
"""
import os, re, posixpath, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

A_RE = re.compile(r'<a\b([^>]*)>(.*?)</a>', re.S | re.I)
HREF_RE = re.compile(r'href\s*=\s*"([^"]*)"', re.I)
SCRIPT_RE = re.compile(r'(?is)<script\b.*?</script>')


def collect():
    files = set()
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [d for d in dn if d not in ('.git', 'node_modules')]
        for f in fn:
            files.add(posixpath.relpath(posixpath.join(dp, f), ROOT))
    return files


def resolve(href, page):
    u = urllib.parse.unquote(href.split('#')[0].split('?')[0])
    if not u:
        return None
    if u.startswith('/'):
        tgt = u.lstrip('/')
    else:
        tgt = posixpath.normpath(posixpath.join(posixpath.dirname(page), u))
    if tgt.startswith('..'):
        return None
    return tgt


def main():
    files = collect()
    pages_stripped = 0
    links = 0
    for page in sorted(p for p in files if p.endswith('.html')):
        path = os.path.join(ROOT, page)
        with open(path, encoding='utf-8', errors='replace') as f:
            src = f.read()
        if '<a' not in src:
            continue
        spans = [(m.start(), m.end()) for m in SCRIPT_RE.finditer(src)]
        changed = [0]

        def repl(m):
            if any(s <= m.start() < e for s, e in spans):
                return m.group(0)
            attrs, inner = m.group(1), m.group(2)
            hm = HREF_RE.search(attrs)
            if not hm:
                return m.group(0)
            h = hm.group(1).strip()
            if not h or h.startswith(('http', 'mailto:', 'tel:', 'javascript:', '#', 'data:', '//')):
                return m.group(0)
            tgt = resolve(h, page)
            if tgt is None:
                return m.group(0)
            if tgt in files or (tgt + '.html') in files or posixpath.join(tgt, 'index.html') in files:
                return m.group(0)
            changed[0] += 1
            return inner

        out = A_RE.sub(repl, src)
        if changed[0]:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(out)
            pages_stripped += 1
            links += changed[0]
    print('pages_stripped=%d links_stripped=%d' % (pages_stripped, links))


if __name__ == '__main__':
    main()
