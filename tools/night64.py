# -*- coding: utf-8 -*-
"""جدول بيانات الأطراف (أول جدول في المعاينة) يبقى جدولًا بيتسحب على الموبايل بدل ما يتحول كروت"""
import os, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ADD = ('  .cb-previewbox .cb-doc > table.cb-t:first-of-type{display:table!important;min-width:560px!important;'
       'width:max-content!important;max-width:none!important;table-layout:auto!important}\n'
       '  .cb-previewbox .cb-doc > table.cb-t:first-of-type tr{display:table-row!important}\n'
       '  .cb-previewbox .cb-doc > table.cb-t:first-of-type th,\n'
       '  .cb-previewbox .cb-doc > table.cb-t:first-of-type td{display:table-cell!important;white-space:normal!important;'
       'word-break:break-word;width:auto!important;padding:6px 8px!important}\n')
n = 0
for p in glob.glob(os.path.join(ROOT, '*-builder.html')):
    s = open(p, encoding='utf-8').read()
    if 'first-of-type' in s:
        continue
    marker = '  .cb-previewbox table.cb-t{min-width:560px!important'
    i = s.find(marker)
    if i < 0:
        print('marker missing in', os.path.basename(p)); continue
    j = s.find('\n', i)
    s = s[:j+1] + ADD + s[j+1:]
    open(p, 'w', encoding='utf-8').write(s); n += 1
print('pages patched:', n)
