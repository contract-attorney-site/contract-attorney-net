# -*- coding: utf-8 -*-
"""نشرة الظهور 2: إزالة وحدات أدسنس · توحيد الخط (محلي مرة واحدة) · تحويلات /en."""
import os, re, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://arabiccontracts.com'
st = {'ads': 0, 'fonts': 0, 'preload': 0}

def pages():
    for p in glob.glob(ROOT + '/**/*.html', recursive=True):
        rel = os.path.relpath(p, ROOT)
        if rel.startswith('assets/') or rel.startswith('.git'):
            continue
        yield p, rel

for path, rel in pages():
    s = open(path, encoding='utf-8').read()
    o = s
    # 1) وحدات إعلانات (حاويات فاضية بلا إعلانات معتمدة)
    s = re.sub(r'[ \t]*<div class="ad-slot"[^>]*>.*?</div>\s*\n?', '', s, flags=re.S)
    s = re.sub(r'[ \t]*<ins class="adsbygoogle".*?</ins>\s*\n?', '', s, flags=re.S)
    if s != o:
        st['ads'] += 1
    o2 = s
    # 2) خطوط جوجل: شيلها واستخدم الخط المحلي
    s = re.sub(r'[ \t]*<link[^>]*fonts\.googleapis\.com[^>]*>\s*\n?', '', s)
    s = re.sub(r'[ \t]*<link[^>]*fonts\.gstatic\.com[^>]*>\s*\n?', '', s)
    if s != o2:
        st['fonts'] += 1
    # 3) preload للخط المحلي لو مش موجود
    if 'tajawal-arabic.woff2' in s and 'rel="preload"' not in s:
        s = re.sub(r'(</head>)',
                   '<link rel="preload" href="%s/assets/fonts/tajawal-arabic.woff2" as="font" type="font/woff2" crossorigin>\n\\1' % B,
                   s, count=1)
        st['preload'] += 1
    if s != o:
        open(path, 'w', encoding='utf-8').write(s)
print('ads=%d fonts=%d preload=%d' % (st['ads'], st['fonts'], st['preload']))

# 4) تحويلات /en للقسمين الناقصين
RED = """<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<title>%s</title><link rel="canonical" href="%s">
<meta http-equiv="refresh" content="0; url=%s">
<meta name="robots" content="noindex,follow">
</head><body><p>انتقل إلى <a href="%s">%s</a>.</p>
<script>location.replace("%s");</script></body></html>"""
for d, target, title in [('en/services', '/services/', 'الخدمات'),
                         ('en/articles', '/articles/', 'المقالات')]:
    p = os.path.join(ROOT, d)
    os.makedirs(p, exist_ok=True)
    f = os.path.join(p, 'index.html')
    if not os.path.exists(f):
        open(f, 'w', encoding='utf-8').write(RED % (title, B + target, B + target, B + target, title, B + target))
        print('redirect:', d)
    else:
        print('exists:', d)
