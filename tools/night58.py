# -*- coding: utf-8 -*-
"""الروابط الميتة في متن المولّد + canonical/og:url على الدومين الصح."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pages = ['contract-builder.html', 'residential-lease-builder.html', 'commercial-lease-builder.html',
         'construction-supervision-builder.html', 'engineering-consultancy-builder.html',
         'equipment-rental-builder.html', 'legal-fees-builder.html']
REPOINT = {'commercial-lease.html': 'services/commercial-lease.html',
           'employment-contract.html': 'services/employment-contracts.html',
           'full-time.html': 'services/employment-contracts.html',
           'legal-fees.html': 'services/legal-fees-contract.html'}
DROP = ['engineering-consultancy-contract.html', 'equipment-rental-contract.html',
        'construction-supervision-contract.html']
for pg in pages:
    p = os.path.join(ROOT, pg)
    s = open(p, encoding='utf-8').read(); o = s
    # canonical + og:url على الدومين الصح
    s = re.sub(r'(<link rel="canonical" href=")https://store\.arabiccontracts\.com/', r'\1https://arabiccontracts.com/', s)
    s = re.sub(r'(<meta property="og:url" content=")https://store\.arabiccontracts\.com/', r'\1https://arabiccontracts.com/', s)
    # إعادة توجيه
    for bad, good in REPOINT.items():
        s = s.replace('href="/' + bad + '"', 'href="/' + good + '"')
        s = s.replace('href="' + bad + '"', 'href="/' + good + '"')
    # شيل الأنكور وسيب النص
    for bad in DROP:
        for pat in [r'<a\b[^>]*href="(?:/[^"]*/)?' + re.escape(bad) + r'"[^>]*>(.*?)</a>',
                    r'<a\b[^>]*href="' + re.escape(bad) + r'"[^>]*>(.*?)</a>']:
            s = re.sub(pat, lambda m: m.group(1), s, flags=re.S)
    if s != o:
        open(p, 'w', encoding='utf-8').write(s)
    print('fixed', pg, 'changed' if s != o else 'unchanged')
