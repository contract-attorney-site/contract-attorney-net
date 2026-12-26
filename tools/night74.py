# -*- coding: utf-8 -*-
"""تركيب mobile-fixes-v3.css من وكيل التوافق: ملف + لينك في ١٣ صفحة + class="pb" على صفحات المولّد"""
import os, re, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = '/downloads/mobile-fixes-v3-d7a32d11.css'
dst = os.path.join(ROOT, 'assets', 'mobile-fixes-v3.css')
shutil.copyfile(SRC, dst)
print('css copied', os.path.getsize(dst))
PAGES = ['index.html', 'services/index.html', 'articles/index.html', 'asila.html', 'contact.html', 'lawyer/index.html',
         'contract-builder.html', 'residential-lease-builder.html', 'legal-fees-builder.html',
         'equipment-rental-builder.html', 'engineering-consultancy-builder.html',
         'construction-supervision-builder.html', 'commercial-lease-builder.html']
LINK = '<link rel="stylesheet" href="/assets/mobile-fixes-v3.css?v=20261226e">\n'
BUILDERS = PAGES[6:]
n = 0
for rel in PAGES:
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p):
        print('missing', rel); continue
    s = open(p, encoding='utf-8').read(); o = s
    if 'mobile-fixes-v3.css' not in s:
        i = s.rfind('</head>')
        s = s[:i] + LINK + s[i:]
    if rel in BUILDERS and re.search(r'<body(?![^>]*class="pb")', s):
        s = re.sub(r'<body(?=[ >])', '<body class="pb"', s, count=1)
    if s != o:
        open(p, 'w', encoding='utf-8').write(s); n += 1
print('pages updated:', n)
