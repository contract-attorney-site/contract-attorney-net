# -*- coding: utf-8 -*-
"""حذف أقسام الشرح والبنود والمكتبة: الصفحات + روابط الهيدر والفوتر + الروابط الداخلية + sitemap"""
import os, re, glob, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEL_DIRS = ['explained', 'clauses']
KEEP_LEGAL = {'testimonials', 'privacy', 'terms', 'disclaimer', 'cookies', 'about', 'contact', 'index.html'}
# ١) حذف المجلدات
removed = 0
for d in DEL_DIRS:
    p = os.path.join(ROOT, d)
    if os.path.isdir(p):
        removed += sum(1 for _ in glob.glob(os.path.join(p, '**', '*.html'), recursive=True))
        shutil.rmtree(p)
lp = os.path.join(ROOT, 'legal')
if os.path.isdir(lp):
    for entry in sorted(os.listdir(lp)):
        if entry in KEEP_LEGAL:
            continue
        ep = os.path.join(lp, entry)
        if os.path.isdir(ep):
            removed += sum(1 for _ in glob.glob(os.path.join(ep, '**', '*.html'), recursive=True))
            shutil.rmtree(ep)
        elif entry.endswith('.html'):
            os.remove(ep); removed += 1
print('pages removed:', removed)

# ٢) روابط الهيدر والفوتر + الروابط الداخلية
NAV_BAD = [r'href="https://arabiccontracts\.com/explained/"', r'href="/explained/"',
           r'href="https://arabiccontracts\.com/clauses/"', r'href="/clauses/"',
           r'href="https://arabiccontracts\.com/legal/"', r'href="/legal/"']
LI_PAT = re.compile(r'<li>\s*<a\b[^>]*href="[^"]*(?:/explained/|/clauses/|/legal/)[^"]*"[^>]*>.*?</a>\s*</li>', re.S)
A_PAT = re.compile(r'<a\b[^>]*href="[^"]*(?:/explained/|/clauses/|/legal/)[^"]*"[^>]*>(.*?)</a>', re.S)
touched = 0
for f in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    if '/.git/' in f:
        continue
    s = open(f, encoding='utf-8').read(); o = s
    s = LI_PAT.sub('', s)          # عناصر قائمة الفوتر
    s = A_PAT.sub(lambda m: m.group(1), s)  # أي أنكور متبقٍ -> نصه
    if s != o:
        open(f, 'w', encoding='utf-8').write(s); touched += 1
print('pages cleaned:', touched)

# ٣) sitemap
sm = os.path.join(ROOT, 'sitemap.xml')
x = open(sm, encoding='utf-8').read()
before = x.count('<loc>')
x2 = re.sub(r'\s*<url><loc>[^<]*(?:/explained/|/clauses/|/legal/(?!testimonials))[^<]*</loc>[^<]*(?:<lastmod>[^<]*</lastmod>)?(?:<priority>[^<]*</priority>)?</url>', '', x)
open(sm, 'w', encoding='utf-8').write(x2)
print('sitemap:', before, '->', x2.count('<loc>'))
