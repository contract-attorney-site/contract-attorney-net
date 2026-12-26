# -*- coding: utf-8 -*-
"""حذف «لا قوالب منسوخة» من عنوان الهيرو وأي مكان (أمر المالك ٢٦ ديسمبر ٨:٠٣م)"""
import os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pats = [
    (r'،\s*<span>لا قوالب منسوخة</span>', ''),
    (r'<span>لا قوالب منسوخة</span>', ''),
    (r'،\s*لا قوالب منسوخة', ''),
    (r'لا قوالب منسوخة', ''),
]
n = 0
for f in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    if '/.git/' in f:
        continue
    s = open(f, encoding='utf-8').read(); o = s
    for a, b in pats:
        s = re.sub(a, b, s)
    if s != o:
        open(f, 'w', encoding='utf-8').write(s); n += 1
print('pages updated:', n)
