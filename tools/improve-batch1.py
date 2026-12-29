#!/usr/bin/env python3
"""دفعة تحسينات آلية: viewport · meta description · og:image · H1 · canonical · تنظيف بقايا."""
import io, os, re, sys

OG = 'https://arabiccontracts.com/og/arabiccontracts-default-1200x630.jpg'
counts = {k: 0 for k in ['viewport','desc','og','h1','canonical','dangling','emptyp']}

def page_url(p):
    rel = os.path.relpath(p, '.').replace(os.sep, '/')
    if rel.endswith('index.html'):
        rel = rel[:-len('index.html')]
    return 'https://arabiccontracts.com/' + rel

for root, dirs, fs in os.walk('.'):
    if '/.git' in root:
        continue
    for f in fs:
        if not f.endswith('.html'):
            continue
        p = os.path.join(root, f)
        try:
            s = io.open(p, encoding='utf-8', errors='surrogateescape').read()
        except Exception:
            continue
        o = s

        if 'name="viewport"' not in s and '<head>' in s:
            s = s.replace('<head>', '<head>\n<meta name="viewport" content="width=device-width,initial-scale=1">', 1)
            counts['viewport'] += 1

        if 'rel="canonical"' not in s and '</head>' in s:
            s = s.replace('</head>', '<link rel="canonical" href="%s">\n</head>' % page_url(p), 1)
            counts['canonical'] += 1

        if '<meta name="description"' not in s:
            m = re.search(r'<p[^>]*>(.*?)</p>', s, re.S)
            if m:
                txt = re.sub(r'<[^>]+>', '', m.group(1))
                txt = re.sub(r'\s+', ' ', txt).strip()
                if len(txt) >= 60:
                    desc = txt[:155].rsplit(' ', 1)[0] + ('…' if len(txt) > 155 else '')
                    desc = desc.replace('"', '&quot;')
                    s = s.replace('</head>', '<meta name="description" content="%s">\n</head>' % desc, 1)
                    counts['desc'] += 1

        if 'property="og:image"' not in s:
            s = s.replace('</head>', '<meta property="og:image" content="%s">\n</head>' % OG, 1)
            counts['og'] += 1

        if not re.search(r'<h1[^>]*>', s):
            t = re.search(r'<title>([^<]*)</title>', s)
            if t and '<body' in s:
                title = t.group(1).split('—')[0].split('|')[0].strip()
                if title:
                    s = re.sub(r'(<body[^>]*>)', r'\1\n<h1 class="auto-h1">%s</h1>' % title, s, count=1)
                    counts['h1'] += 1

        s2 = re.sub(r'\s*·\s*للتواصل:\s*(?=[<·])', '', s)
        s2 = s2.replace('محفوظة·', 'محفوظة ·')
        s2 = re.sub(r'<p>\s*</p>', '', s2)
        if s2 != s:
            counts['dangling'] += 1 if s2 != s else 0
            s = s2

        if s != o:
            io.open(p, 'w', encoding='utf-8', errors='surrogateescape').write(s)

print(counts)
