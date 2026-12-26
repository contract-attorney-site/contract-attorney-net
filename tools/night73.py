# -*- coding: utf-8 -*-
"""زر واتس 64px على كل الصفحات: بلوك نهائي بمحدد أقوى ما يمكن"""
import os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BLOCK = """
/* WA-FAB-FINAL 2026-12-26: زر واتس ٦٤px ثابت أسفل الركن — يتغلب على أي قاعدة سابقة */
html body a.wafloat.wafloat.wafloat{display:flex!important;position:fixed!important;top:auto!important;right:auto!important;
 left:16px!important;bottom:16px!important;width:64px!important;height:64px!important;min-width:64px!important;
 min-height:64px!important;max-width:none!important;max-height:none!important;border-radius:50%!important;
 background:#25D366!important;color:#fff!important;align-items:center!important;justify-content:center!important;
 z-index:2147483000!important;box-shadow:0 6px 20px rgba(0,0,0,.30)!important;border:0!important;opacity:1!important;
 pointer-events:auto!important;transform:none!important;padding:0!important;margin:0!important;line-height:1!important;overflow:hidden!important}
html body a.wafloat.wafloat.wafloat svg{width:36px!important;height:36px!important;fill:#fff!important;color:#fff!important;display:block!important}
@media (max-width:640px){html body a.wafloat.wafloat.wafloat{width:60px!important;height:60px!important;min-width:60px!important;min-height:60px!important;left:14px!important;bottom:18px!important}
html body a.wafloat.wafloat.wafloat svg{width:34px!important;height:34px!important}}
"""
n = 0
for p in glob.glob(os.path.join(ROOT, '**', '*.css'), recursive=True):
    if '/.git/' in p: continue
    s = open(p, encoding='utf-8').read()
    if 'WA-FAB-FINAL 2026-12-26' in s: continue
    open(p, 'w', encoding='utf-8').write(s + BLOCK); n += 1
for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    if '/.git/' in p: continue
    s = open(p, encoding='utf-8').read(); o = s
    if 'class="wafloat"' in s and 'WA-FAB-FINAL 2026-12-26' not in s:
        i = s.rfind('</style>')
        if i > 0:
            s = s[:i] + BLOCK + s[i:]
    s = re.sub(r'(style\.css\?v=)[0-9a-z]+', r'\g<1>20261226f', s)
    s = re.sub(r'(mobile-fixes-v2\.css\?v=)[0-9a-z]+', r'\g<1>20261226f', s)
    if s != o:
        open(p, 'w', encoding='utf-8').write(s)
print('css files:', n)
