# -*- coding: utf-8 -*-
"""شريط الأرقام على الموبايل ٢×٢ متساويين: إلغاء span للخانة الأخيرة"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read()
n = 0
def fix(m):
    global n
    blk = m.group(0)
    if 'span 2' in blk:
        n += 1
        return blk.replace('grid-column: span 2;', 'grid-column: auto;')
    return blk
s = re.sub(r'\.stat-item:last-child\s*\{[^}]*\}', fix, s)
open(p, 'w', encoding='utf-8').write(s)
print('last-child span removed:', n)
