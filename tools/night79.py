# -*- coding: utf-8 -*-
"""night79 — أمر المالك ٢٦ ديسمبر: حذف قسم «نطاق عملنا» (#domains) من الرئيسية."""
import re

p = 'index.html'
s = open(p, encoding='utf-8').read()
i = s.find('id="domains"')
if i < 0:
    print('already removed'); raise SystemExit
start = s.rfind('<!--', 0, s.rfind('<section', 0, i))
end = s.find('</section>', i) + len('</section>')
s2 = re.sub(r'\n{3,}', '\n\n', s[:start] + s[end:].lstrip('\n'))
open(p, 'w', encoding='utf-8').write(s2)
print('removed', end - start, 'chars')
