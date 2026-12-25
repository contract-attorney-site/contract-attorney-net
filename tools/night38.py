# -*- coding: utf-8 -*-
"""خط واحد فقط: Tajawal بوزنين (400/700). شيل Cairo و500/800 من الرئيسية."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read(); o = s
# احذف @font-face الخاصة بـ Cairo و500/800
s = re.sub(r'@font-face\{font-family:"Cairo".*?\}\n', '', s, flags=re.S)
s = re.sub(r'@font-face\{font-family:"Tajawal";font-style:normal;font-weight:500;.*?\}\n', '', s, flags=re.S)
s = re.sub(r'@font-face\{font-family:"Tajawal";font-style:normal;font-weight:800;.*?\}\n', '', s, flags=re.S)
# preloads: خلي 400 و700 بس
s = re.sub(r'<link rel="preload" href="/assets/fonts/tajawal-(?:500|800)-arabic\.woff2"[^>]*>\n?', '', s)
if 'tajawal-arabic.woff2' not in s:
    s = s.replace('<link rel="preload" href="/assets/fonts/tajawal-700-arabic.woff2"',
                  '<link rel="preload" href="/assets/fonts/tajawal-arabic.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="preload" href="/assets/fonts/tajawal-700-arabic.woff2"', 1)
# Cairo -> Tajawal
s = s.replace("'Cairo'", "'Tajawal'").replace('"Cairo"', '"Tajawal"')
if s != o:
    open(p, 'w', encoding='utf-8').write(s)
    print('index fonts trimmed; cairo left:', s.count('Cairo'))
