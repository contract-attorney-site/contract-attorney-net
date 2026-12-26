# -*- coding: utf-8 -*-
"""الرئيسية بخلفية بيضاء (أمر المالك ٢٦ ديسمبر ٨:٠٥م) — بدون لمس المتغيرات المشتركة"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read()
if 'HOME-WHITE 2026-12-26' in s:
    print('already applied'); raise SystemExit
CSS = ('\n/* HOME-WHITE 2026-12-26: الرئيسية بخلفية بيضاء — الكحلي والذهبي والنصوص والكروت زي ما هي */\n'
       'html body{background:#FFFFFF!important}\n'
       'html body .section{background:#FFFFFF!important}\n'
       'html body .section-alt,html body .alt{background:#FFFFFF!important}\n')
i = s.rfind('</style>')
if i < 0:
    print('no style block'); raise SystemExit
s = s[:i] + CSS + s[i:]
open(p, 'w', encoding='utf-8').write(s)
print('home white applied')
