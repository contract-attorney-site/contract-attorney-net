# -*- coding: utf-8 -*-
"""تكملة: شيل أنكور التلاتة اللي ملهاش مقابل + residential-lease"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pages = ['contract-builder.html', 'residential-lease-builder.html', 'commercial-lease-builder.html',
         'construction-supervision-builder.html', 'engineering-consultancy-builder.html',
         'equipment-rental-builder.html', 'legal-fees-builder.html']
DROP = ['engineering-consultancy-contract.html', 'equipment-rental-contract.html',
        'construction-supervision-contract.html']
for pg in pages:
    p = os.path.join(ROOT, pg)
    s = open(p, encoding='utf-8').read(); o = s
    s = s.replace('href="/residential-lease.html"', 'href="/services/residential-lease.html"')
    s = s.replace('href="residential-lease.html"', 'href="/services/residential-lease.html"')
    for bad in DROP:
        s = re.sub(r'<a\b[^>]*href="/?' + re.escape(bad) + r'"[^>]*>(.*?)</a>', r'\1', s, flags=re.S)
    if s != o:
        open(p, 'w', encoding='utf-8').write(s)
    print('v2', pg, 'changed' if s != o else 'unchanged')
