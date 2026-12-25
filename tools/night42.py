# -*- coding: utf-8 -*-
"""كسر كاش mobile-fixes-v2.css بعد تعديل قاعدة الشرائح."""
import os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
n = 0
for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    if '/.git/' in p: continue
    s = open(p, encoding='utf-8').read(); o = s
    s = re.sub(r'mobile-fixes-v2\.css\?v=[0-9a-z]+', 'mobile-fixes-v2.css?v=20261226a', s)
    if s != o:
        open(p, 'w', encoding='utf-8').write(s); n += 1
print('pages cache-busted:', n)
