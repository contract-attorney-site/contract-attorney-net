# -*- coding: utf-8 -*-
"""إضافة آخر ٦٧٩ بايت من وكيل التوافق لـv3 + تغطية زر واتس لو مش <a>"""
import os, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAIL = """
@media (max-width: 860px) {
  .blog-cats a, .blog-tag, .hd ~ main figcaption { font-size: 14px !important; }
  .blog-cats a { min-height: 44px; display: inline-flex; align-items: center; }
  html body .ccbar span.cct, html body .ccbar a, html body .ccbar button.ccb { font-size: 13.5px !important; }
}
"""
v3 = os.path.join(ROOT, 'assets', 'mobile-fixes-v3.css')
s = open(v3, encoding='utf-8').read()
if 'blog-cats a' not in s:
    open(v3, 'a', encoding='utf-8').write(TAIL); print('v3 tail appended')
BLOCK = """
/* WA-FAB-ANY 2026-12-26: نفس الزر لو العنصر مش <a> */
.wafloat.wa-cover.wa-cover.wa-cover,.wafloat.wafloat.wafloat.wafloat{width:60px!important;height:60px!important;
 min-width:60px!important;min-height:60px!important;max-height:none!important;border-radius:50%!important;
 display:flex!important;position:fixed!important;left:14px!important;bottom:18px!important;align-items:center!important;
 justify-content:center!important;background:#25D366!important;z-index:2147483000!important;overflow:hidden!important}
.wafloat.wa-cover.wa-cover.wa-cover svg,.wafloat.wafloat.wafloat.wafloat svg{width:34px!important;height:34px!important;fill:#fff!important}
"""
for p in glob.glob(os.path.join(ROOT, '**', '*.css'), recursive=True):
    if '/.git/' in p: continue
    c = open(p, encoding='utf-8').read()
    if 'WA-FAB-ANY 2026-12-26' in c: continue
    open(p, 'w', encoding='utf-8').write(c + BLOCK)
print('ok')
