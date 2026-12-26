# -*- coding: utf-8 -*-
"""شريط الأرقام ٢×٢ على الموبايل + شيل ١٤ كارت بايت من صفحة الخدمات + سطر الدفع بعد الاستلام"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ١) شريط الأرقام: ٢×٢ على الموبايل
p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read()
old = '@media(max-width:640px){.domain-card,.service-card,.sample-card{padding:12px 16px}\n .stats-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}}'
new = ('@media(max-width:640px){.domain-card,.service-card,.sample-card{padding:12px 16px}\n'
       ' .stats-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}}')
if old in s:
    s = s.replace(old, new); print('stats grid 2x2 on mobile')
else:
    m = re.search(r'\.stats-grid\{display:grid;grid-template-columns:repeat\(4,1fr\)[^}]*\}', s)
    if m:
        s = s[:m.start()] + '.stats-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}' + s[m.end():]
        print('stats grid patched (fallback)')
    else:
        print('WARN stats-grid rule not found')
open(p, 'w', encoding='utf-8').write(s)

# ٢) صفحة الخدمات: شيل الكروت الأربعتاشر + سطر الدفع
DUP = ['construction-contracts.html', 'commercial-lease.html', 'sale-contract.html',
       'petition-letter.html', 'grievance-letter.html', 'terms-of-use.html',
       'guardianship-contract.html', 'legal-fees-contract.html', 'investment-contract.html',
       'sale-promise-contract.html', 'development-contract.html', 'photography-contract.html',
       'design-contract.html', 'engineering-supervision-contract.html']
q = os.path.join(ROOT, 'services', 'index.html')
t = open(q, encoding='utf-8').read()
cards = re.findall(r'<a class="card".*?</a>', t, re.S)
removed = 0
for c in cards:
    href = re.search(r'href="([^"]+)"', c).group(1)
    if href.rsplit('/', 1)[-1] in DUP and 'صياغة ومراجعة تعاقدية عن بُعد' in c:
        t = t.replace(c, ''); removed += 1
print('cards removed:', removed)

line = '\n    <p style="margin:6px 0 0;font-weight:700">الدفع بعد الاستلام والقبول</p>'
m = re.search(r'<p class="lede">.*?</p>', t, re.S)
if m and 'الدفع بعد الاستلام والقبول' not in t:
    t = t[:m.end()] + line + t[m.end():]
    print('payment line added')
open(q, 'w', encoding='utf-8').write(t)
print('cards left:', len(re.findall(r'<a class="card"', t)))
