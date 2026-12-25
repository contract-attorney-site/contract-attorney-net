# -*- coding: utf-8 -*-
"""CLS/TBT: preload خط Amiri (عناوين مجموعات التصنيفات) + شيل مدير كوكيز مكرر (cookie.js)."""
import os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AMIRI = '<link rel="preload" href="/fonts/1bb63954-J7aRnpd8CGxBHpUrtLMA7w.woff2" as="font" type="font/woff2" crossorigin>\n'
n = 0
for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    if '/.git/' in p: continue
    s = open(p, encoding='utf-8').read()
    if 'fonts.css' not in s or '1bb63954' in s:
        continue
    s = s.replace('</head>', AMIRI + '</head>', 1)
    open(p, 'w', encoding='utf-8').write(s); n += 1
print('amiri preload pages:', n)

m = 0
for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    if '/.git/' in p: continue
    s = open(p, encoding='utf-8').read(); o = s
    if 'cookie-consent.js' not in s:
        continue
    s = re.sub(r'\s*<script[^>]*src="/assets/cookie\.js[^"]*"[^>]*>\s*</script>', '', s)
    if s != o:
        open(p, 'w', encoding='utf-8').write(s); m += 1
print('duplicate consent manager removed from:', m)
