# -*- coding: utf-8 -*-
"""خط واحد نهائي: إزالة preload لخط Amiri + فرض Tajawal على كل العناصر."""
import os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

n = 0
for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    if '/.git/' in p: continue
    s = open(p, encoding='utf-8').read(); o = s
    s = re.sub(r'\s*<link rel="preload" href="/fonts/1bb63954-[^"]*"[^>]*>', '', s)
    if s != o:
        open(p, 'w', encoding='utf-8').write(s); n += 1
print('amiri preload removed from:', n)

RULE = ('\n/* FONT-ONE: عائلة واحدة (Tajawal) بوزنين على كل العناصر */\n'
        'body,body *{font-family:"Tajawal",system-ui,-apple-system,"Segoe UI",Tahoma,sans-serif!important}\n')
for rel in ['assets/css/hf.css', 'assets/theme-palette.css', 'store-assets/style.css', 'fonts.css', 'style.css']:
    fp = os.path.join(ROOT, rel)
    if not os.path.exists(fp):
        continue
    c = open(fp, encoding='utf-8').read()
    if 'FONT-ONE' in c:
        continue
    open(fp, 'w', encoding='utf-8').write(c + RULE)
    print('rule added:', rel)
