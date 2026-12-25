# -*- coding: utf-8 -*-
"""(١) شيل بانر التحميل. (٢) تباين روابط الهيدر (كريمي على الغامق). (٣) توحيد الصفحات المكررة."""
import os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://arabiccontracts.com'

# ---------- ١) البانر ----------
removed = 0
for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    s = open(p, encoding='utf-8').read()
    if 'banner_1200x630' not in s:
        continue
    new = re.sub(r'\s*<p>\s*<img[^>]*banner_1200x630[^>]*>\s*</p>', '', s)
    new = re.sub(r'\s*<img[^>]*banner_1200x630[^>]*>', '', new)
    if new != s:
        open(p, 'w', encoding='utf-8').write(new); removed += 1
print('banner removed from pages:', removed)
bp = os.path.join(ROOT, 'assets', 'banner_1200x630.webp')
if os.path.exists(bp):
    os.remove(bp); print('banner asset deleted')

# ---------- ٢) تباين الهيدر ----------
hf = os.path.join(ROOT, 'assets', 'css', 'hf.css')
s = open(hf, encoding='utf-8').read()
if 'HEADER-CONTRAST-FIX' not in s:
    s += ('\n/* HEADER-CONTRAST-FIX: نص الهيدر فاتح على الخلفية الغامقة (AA) */\n'
          '.site-header a,.site-header .brand,.site-header .brand b,.site-header .site-nav a,'
          '.site-header .nav-toggle,.site-header span{color:#EAF2F9!important}\n'
          '.site-header .site-nav a:hover,.site-header a:hover{color:#D9B87C!important}\n')
    open(hf, 'w', encoding='utf-8').write(s)
    print('header contrast rule added')

# ---------- ٣) توحيد الصفحات المكررة ----------
RED = """<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<title>%s</title>
<link rel="canonical" href="%s/%s.html">
<meta http-equiv="refresh" content="0; url=%s/%s.html">
<meta name="robots" content="noindex,follow">
</head><body><p>انتقل إلى <a href="%s/%s.html">%s</a>.</p>
<script>location.replace("%s/%s.html");</script></body></html>"""
for d, title in [('about', 'من نحن'), ('contact', 'اتصل بنا'), ('terms', 'الشروط والأحكام'), ('disclaimer', 'إخلاء المسؤولية')]:
    src = os.path.join(ROOT, d, 'index.html'); dst = os.path.join(ROOT, d + '.html')
    if not os.path.exists(src) or not os.path.exists(dst):
        print('skip', d); continue
    open(src, 'w', encoding='utf-8').write(RED % (title, B, d, B, d, B, d, title, B, d))
    print('dedupe ->', d)
