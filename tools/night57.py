# -*- coding: utf-8 -*-
"""دفعة المولّد: هيدر وفوتر الموقع اللايف + شيل الصياغة الدعائية. المحرك والبيانات ماتلمستش."""
import os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STD = open(os.path.join(ROOT, 'document-file-cover.html'), encoding='utf-8').read()
h = re.search(r'<header\b.*?</header>', STD, re.S).group(0)
f = re.search(r'<footer\b.*?</footer>', STD, re.S).group(0)

CSS = ('<link rel="stylesheet" href="/fonts.css?v=1d2ea5d1">\n'
       '<link rel="stylesheet" href="/assets/theme-palette.css?v=20261226c">\n'
       '<link rel="stylesheet" href="/style.css?v=20261226c">\n'
       '<link rel="stylesheet" href="/assets/footer-mobile-fix.css?v=c70e1734">\n')

pages = ['contract-builder.html', 'residential-lease-builder.html', 'commercial-lease-builder.html',
         'construction-supervision-builder.html', 'engineering-consultancy-builder.html',
         'equipment-rental-builder.html', 'legal-fees-builder.html']
for pg in pages:
    p = os.path.join(ROOT, pg)
    s = open(p, encoding='utf-8').read()
    # شيل الصياغة الدعائية من المتن والوصف
    s = s.replace('جاهز للتحميل بصيغة Word وPDF', 'جاهز بصيغة Word وPDF')
    s = s.replace('جاهزة للتحميل Word وPDF', 'جاهزة بصيغة Word وPDF')
    s = s.replace('جاهز للتحميل Word وPDF', 'جاهز بصيغة Word وPDF')
    # هيدر وفوتر الموقع
    s = re.sub(r'<header\b.*?</header>', lambda m: h, s, count=1, flags=re.S)
    s = re.sub(r'<footer\b.*?</footer>', lambda m: f, s, count=1, flags=re.S)
    # CSS الموقع
    if '/style.css?v=' not in s:
        s = s.replace('</head>', CSS + '</head>', 1)
    s = s.replace('href="product-blog.css', 'href="/product-blog.css')
    open(p, 'w', encoding='utf-8').write(s)
    print('done', pg)
