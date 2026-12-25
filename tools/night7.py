# -*- coding: utf-8 -*-
"""إصلاح اختفاء عنوان القسم تحت الهيدر اللاصق (scroll-margin)."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = os.path.join(ROOT, 'assets', 'css', 'style.css')
RULE = '\n/* scroll-margin 2026-12-25: عنوان القسم ما يختفيش تحت الهيدر اللاصق */\n[id]{scroll-margin-top:96px}\n@media(max-width:900px){[id]{scroll-margin-top:76px}}\n'
c = open(CSS, encoding='utf-8').read()
if 'scroll-margin 2026-12-25' not in c:
    open(CSS, 'w', encoding='utf-8').write(c.rstrip() + RULE)
    print('style.css updated')
IDX = os.path.join(ROOT, 'index.html')
s = open(IDX, encoding='utf-8').read()
if 'scroll-margin 2026-12-25' not in s:
    s = s.replace('</style>', '\n/* scroll-margin 2026-12-25 */\n[id]{scroll-margin-top:96px}\n@media(max-width:900px){[id]{scroll-margin-top:76px}}\n</style>', 1)
    open(IDX, 'w', encoding='utf-8').write(s)
    print('index.html updated')
