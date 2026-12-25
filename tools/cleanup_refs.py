# -*- coding: utf-8 -*-
"""تنضيف إشارات الـ<head> للصفحات الممسوحة + شيل ليبل «العقود المتاحة» من الهيدر.

أمر المالك ٢٥ ديسمبر ٢٠٢٦: صفر إشارة hreflang/canonical لمسار ٤٠٤، وشيل الليبل
اللي بقى نص من غير لينك بعد مسح الكتالوج.
"""
import os, re, posixpath, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LINK_RE = re.compile(r'<link\b[^>]*>', re.I)
LABEL = 'العقود المتاحة'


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
    tgt = u.lstrip('/') if u.startswith('/') else posixpath.normpath(
        posixpath.join(posixpath.dirname(page), u))
    return None if tgt.startswith('..') else tgt


def main():
    files = collect()
    pages = 0
    links = 0
    labels = 0
    for page in sorted(p for p in files if p.endswith('.html')):
        path = os.path.join(ROOT, page)
        with open(path, encoding='utf-8', errors='replace') as f:
            src = f.read()
        orig = src
        n_link = [0]

        def repl(m):
            tag = m.group(0)
            rel = re.search(r'rel\s*=\s*"([^"]*)"', tag, re.I)
            hm = re.search(r'href\s*=\s*"([^"]*)"', tag, re.I)
            if not (rel and hm):
                return tag
            kind = rel.group(1).lower()
            if not any(k in kind for k in ('canonical', 'alternate')):
                return tag
            h = hm.group(1).strip()
            if h.startswith(('http', '//', 'data:')):
                return tag
            tgt = resolve(h, page)
            if tgt is None:
                return tag
            if tgt in files or (tgt + '.html') in files or posixpath.join(tgt, 'index.html') in files:
                return tag
            n_link[0] += 1
            return ''

        src = LINK_RE.sub(repl, src)
        # شيل ليبل «العقود المتاحة» اللي بقى نص بدون لينك جوه <nav>
        def nav_fix(m):
            nonlocal labels
            open_tag = m.group(1)
            inner = m.group(2)
            if LABEL in inner:
                before = inner
                new = re.sub(r'^\s*' + re.escape(LABEL) + r'\s*', '', inner)
                new = new.replace('>' + LABEL + '<', '><')
                new = re.sub(r'(?m)^\s*' + re.escape(LABEL) + r'\s*$', '', new)
                if new != before:
                    labels += 1
                return open_tag + new + '</nav>'
            return m.group(0)

        src = re.sub(r'(?is)(<nav[^>]*>)(.*?)</nav>', nav_fix, src)
        if src != orig:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(src)
            pages += 1
            links += n_link[0]
    print('pages_changed=%d head_refs_removed=%d nav_labels_removed=%d' % (pages, links, labels))


if __name__ == '__main__':
    main()
