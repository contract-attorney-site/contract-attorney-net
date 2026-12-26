# -*- coding: utf-8 -*-
"""تحويل صفحة المصدر لتحويل 301-شكل + تصحيح الخريطة والروابط الداخلية لصفحة /document-file-cover.html"""
import os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://arabiccontracts.com'
OLD = B + '/explained/document-file-cover.html'
NEW = B + '/document-file-cover.html'
TITLE = 'غلاف ملف مستندات: صيغة ونموذج مكتوب'

stub = ('<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">\n'
        '<title>%s</title>\n'
        '<link rel="canonical" href="%s">\n'
        '<meta http-equiv="refresh" content="0; url=%s">\n'
        '<meta name="robots" content="noindex,follow">\n'
        '</head><body><p>انتقل إلى <a href="%s">%s</a>.</p>\n'
        '<script>location.replace("%s");</script></body></html>\n') % (TITLE, NEW, NEW, NEW, TITLE, NEW)
p = os.path.join(ROOT, 'explained', 'document-file-cover.html')
open(p, 'w', encoding='utf-8').write(stub)
print('source -> redirect')

# الخريطة
sm = os.path.join(ROOT, 'sitemap.xml')
s = open(sm, encoding='utf-8').read()
if NEW not in s:
    s = s.replace(OLD, NEW)
    open(sm, 'w', encoding='utf-8').write(s)
    print('sitemap: old -> new')

# الروابط الداخلية
n = 0
for f in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    if '/.git/' in f or f.endswith('explained/document-file-cover.html'):
        continue
    t = open(f, encoding='utf-8').read()
    if 'explained/document-file-cover' not in t:
        continue
    t2 = t.replace(B + '/explained/document-file-cover.html', NEW).replace('/explained/document-file-cover.html', '/document-file-cover.html')
    if t2 != t:
        open(f, 'w', encoding='utf-8').write(t2); n += 1
print('links repointed in', n, 'pages')
