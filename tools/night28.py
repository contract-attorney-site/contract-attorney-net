# -*- coding: utf-8 -*-
"""إزالة الألماني: كل صفحات /de/ تحويل للرئيسية + noindex."""
import os, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://arabiccontracts.com'
RED = """<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<title>arabiccontracts.com</title>
<link rel="canonical" href="%s/">
<meta http-equiv="refresh" content="0; url=%s/">
<meta name="robots" content="noindex,nofollow">
</head><body><p><a href="%s/">arabiccontracts.com</a></p>
<script>location.replace("%s/");</script></body></html>""" % (B, B, B, B)
n = 0
for p in glob.glob(os.path.join(ROOT, 'de', '**', '*.html'), recursive=True):
    open(p, 'w', encoding='utf-8').write(RED); n += 1
print('de redirects:', n)
# أي ملف sitemap خاص بالألماني
for f in ['de/sitemap.xml', 'de/index.xml']:
    fp = os.path.join(ROOT, f)
    if os.path.exists(fp):
        os.remove(fp); print('removed', f)
