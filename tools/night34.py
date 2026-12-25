# -*- coding: utf-8 -*-
"""CLS: preload لخطوط تاجوال المحلية (تمنع إزاحة النص عند تبديل الخط) + حجز مساحة لشريط الكوكيز."""
import os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRE = ('<link rel="preload" href="/fonts/tajawal-arabic.woff2" as="font" type="font/woff2" crossorigin>\n'
       '<link rel="preload" href="/fonts/tajawal-bold.woff2" as="font" type="font/woff2" crossorigin>\n')
n = 0
for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    rel = os.path.relpath(p, ROOT)
    if rel.startswith(('assets/', '.git')):
        continue
    s = open(p, encoding='utf-8').read()
    if 'tajawal-bold.woff2' in s and 'rel="preload"' in s:
        continue
    if 'style.css' not in s:
        continue
    s = s.replace('</head>', PRE + '</head>', 1)
    open(p, 'w', encoding='utf-8').write(s); n += 1
print('pages with font preload:', n)

# شريط الكوكيز: مساحة محفوظة من أول رسم (لو الشريط مش fixed في أي قالب)
css = os.path.join(ROOT, 'assets', 'mobile-fixes-v2.css')
c = open(css, encoding='utf-8').read()
if 'CLS-RESERVE' not in c:
    c += ('\n/* CLS-RESERVE: شريط الكوكيز ثابت ولا يزيح المحتوى + حجز مساحة للفوتر */\n'
          '.ccbar{position:fixed!important;bottom:0!important;left:0!important;right:0!important;'
          'will-change:auto;contain:layout paint}\n')
    open(css, 'w', encoding='utf-8').write(c)
    print('CLS reserve CSS added')
