# -*- coding: utf-8 -*-
"""تكبير زر واتس على كل الصفحات: محدد أقوى يغلب قواعد mobile-fixes"""
import os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
n = 0
files = [p for p in glob.glob(os.path.join(ROOT, '**', '*.css'), recursive=True) if '/.git/' not in p]
files += [p for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True) if '/.git/' not in p]
for p in files:
    s = open(p, encoding='utf-8').read(); o = s
    s = s.replace('html body .wafloat svg', 'html body a.wafloat.wafloat svg')
    s = s.replace('html body .wafloat span', 'html body a.wafloat.wafloat span')
    s = s.replace('html body .wafloat:hover,html body .wafloat:focus-visible',
                  'html body a.wafloat.wafloat:hover,html body a.wafloat.wafloat:focus-visible')
    s = s.replace('html body .wafloat{', 'html body a.wafloat.wafloat{')
    s = re.sub(r'(style\.css\?v=)[0-9a-z]+', r'\g<1>20261226e', s)
    s = re.sub(r'(mobile-fixes-v2\.css\?v=)[0-9a-z]+', r'\g<1>20261226e', s)
    if s != o:
        open(p, 'w', encoding='utf-8').write(s); n += 1
print('files updated:', n)
