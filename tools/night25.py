# -*- coding: utf-8 -*-
"""الأداء: خطوط محلية بدل Google Fonts في الرئيسية + preload (بدون تغيير شكل)."""
import os, re, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = {
 'cairo-arabic.woff2': 'https://fonts.gstatic.com/s/cairo/v31/SLXVc1nY6HkvangtZmpQdkhzfH5lkSscQyyS4J0.woff2',
 'tajawal-500-arabic.woff2': 'https://fonts.gstatic.com/s/tajawal/v12/Iurf6YBj_oCad4k1l8KiHrRpiYlJ.woff2',
 'tajawal-700-arabic.woff2': 'https://fonts.gstatic.com/s/tajawal/v12/Iurf6YBj_oCad4k1l4qkHrRpiYlJ.woff2',
 'tajawal-800-arabic.woff2': 'https://fonts.gstatic.com/s/tajawal/v12/Iurf6YBj_oCad4k1l5anHrRpiYlJ.woff2',
}
d = os.path.join(ROOT, 'assets', 'fonts'); os.makedirs(d, exist_ok=True)
for name, url in FONTS.items():
    p = os.path.join(d, name)
    if os.path.exists(p) and os.path.getsize(p) > 3000:
        print('font exists', name); continue
    try:
        urllib.request.urlretrieve(url, p); print('font', name, os.path.getsize(p))
    except Exception as e:
        print('font FAIL', name, e)

AR = 'U+0600-06FF, U+0750-077F, U+08A0-08FF, U+200C-200E, U+2010-2011, U+204F, U+2E41, U+FB50-FDFF, U+FE70-FE74, U+FE76-FEFC'
FACE = ('<style>\n'
 '@font-face{font-family:"Cairo";font-style:normal;font-weight:400 700;font-display:swap;'
 'src:url("/assets/fonts/cairo-arabic.woff2") format("woff2");unicode-range:%s;}\n'
 '@font-face{font-family:"Tajawal";font-style:normal;font-weight:500;font-display:swap;'
 'src:url("/assets/fonts/tajawal-500-arabic.woff2") format("woff2");unicode-range:%s;}\n'
 '@font-face{font-family:"Tajawal";font-style:normal;font-weight:700;font-display:swap;'
 'src:url("/assets/fonts/tajawal-700-arabic.woff2") format("woff2");unicode-range:%s;}\n'
 '@font-face{font-family:"Tajawal";font-style:normal;font-weight:800;font-display:swap;'
 'src:url("/assets/fonts/tajawal-800-arabic.woff2") format("woff2");unicode-range:%s;}\n'
 '</style>\n') % (AR, AR, AR, AR)

for page in ['index.html']:
    p = os.path.join(ROOT, page)
    s = open(p, encoding='utf-8').read(); o = s
    if '/assets/fonts/tajawal-700-arabic.woff2' in s:
        print('skip (already local)', page); continue
    s = re.sub(r'<link rel="preconnect" href="https://fonts\.googleapis\.com">\s*', '', s)
    s = re.sub(r'<link rel="preconnect" href="https://fonts\.gstatic\.com"[^>]*>\s*', '', s)
    s = re.sub(r'<link href="https://fonts\.googleapis\.com/css2[^"]*" rel="stylesheet">\s*', '', s)
    pre = ('<link rel="preload" href="/assets/fonts/tajawal-700-arabic.woff2" as="font" type="font/woff2" crossorigin>\n'
           '<link rel="preload" href="/assets/fonts/tajawal-500-arabic.woff2" as="font" type="font/woff2" crossorigin>\n')
    s = s.replace('</head>', FACE + pre + '</head>', 1)
    open(p, 'w', encoding='utf-8').write(s)
    print('patched', page, 'google left:', 'fonts.googleapis' in s)
