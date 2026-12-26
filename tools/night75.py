# -*- coding: utf-8 -*-
"""زر واتس: تغطية نسخة wa-cover (44px) اللي بتظهر في صفحات المقالات"""
import os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BLOCK = """
/* WA-FAB-COVER 2026-12-26: نسخة wa-cover كانت بتحبس الزر على 44px */
html body a.wafloat.wa-cover.wa-cover,html body a.wa-cover.wafloat.wa-cover{width:60px!important;height:60px!important;
 min-width:60px!important;min-height:60px!important;max-height:none!important;border-radius:50%!important;
 display:flex!important;position:fixed!important;left:14px!important;bottom:18px!important;align-items:center!important;
 justify-content:center!important;background:#25D366!important;z-index:2147483000!important;overflow:hidden!important}
html body a.wafloat.wa-cover.wa-cover svg,html body a.wa-cover.wafloat.wa-cover svg{width:34px!important;height:34px!important;fill:#fff!important}
"""
for p in glob.glob(os.path.join(ROOT, '**', '*.css'), recursive=True):
    if '/.git/' in p: continue
    s = open(p, encoding='utf-8').read()
    if 'WA-FAB-COVER 2026-12-26' in s: continue
    open(p, 'w', encoding='utf-8').write(s + BLOCK)
for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    if '/.git/' in p: continue
    s = open(p, encoding='utf-8').read(); o = s
    s = re.sub(r'(style\.css\?v=)[0-9a-z]+', r'\g<1>20261226g', s)
    s = re.sub(r'(mobile-fixes-v2\.css\?v=)[0-9a-z]+', r'\g<1>20261226g', s)
    s = re.sub(r'(mobile-fixes-v3\.css\?v=)[0-9a-z]+', r'\g<1>20261226g', s)
    if s != o:
        open(p, 'w', encoding='utf-8').write(s)
print('done')
