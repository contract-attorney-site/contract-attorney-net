# -*- coding: utf-8 -*-
"""تراجع عن دمج CSS: إرجاع روابط الملفات الثمانية بترتيبها الأصلي (الدمج كسر ترتيب الطبقات)."""
import os, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LINKS = ('<link rel="stylesheet" href="/style.css?v=20261225h">\n'
 '<link rel="stylesheet" href="/fonts.css?v=1d2ea5d1">\n'
 '<link rel="stylesheet" href="/assets/mobile-fixes-v2.css?v=5d1a3aa3">\n'
 '<link rel="stylesheet" href="/assets/ac-blocks.css?v=6fddc5d7">\n'
 '<link rel="stylesheet" href="/assets/footer-mobile-fix.css?v=c70e1734">\n'
 '<link rel="stylesheet" href="/assets/adsterra-fix.css?v=d4fd9730">\n'
 '<link rel="stylesheet" href="/assets/theme-palette.css?v=c5fca741">\n'
 '<link rel="stylesheet" href="/assets/css/hf.css?v=1">')
n = 0
for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    rel = os.path.relpath(p, ROOT)
    if rel.startswith(('en/', 'assets/', '.git')):
        continue
    s = open(p, encoding='utf-8').read()
    if 'site.css?v=20261225u' not in s:
        continue
    s = s.replace('<link rel="stylesheet" href="/site.css?v=20261225u">', LINKS, 1)
    open(p, 'w', encoding='utf-8').write(s); n += 1
print('reverted pages:', n)
sc = os.path.join(ROOT, 'site.css')
if os.path.exists(sc):
    os.remove(sc); print('site.css removed')
