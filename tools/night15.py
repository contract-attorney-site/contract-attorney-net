# -*- coding: utf-8 -*-
"""صفحة قراءة كاملة لعقد إدارة حسابات التواصل الاجتماعي (نص العقد كما هو) + ربطها من الرئيسية."""
import os, re, html, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://arabiccontracts.com'
SRC = os.path.join(ROOT, 'store-assets', 'files', 'social-media-management.docx')
z = zipfile.ZipFile(SRC)
x = z.read('word/document.xml').decode('utf-8')
paras = re.findall(r'<w:p[ >].*?</w:p>', x, flags=re.S)
out = []
for p in paras:
    t = ''.join(re.findall(r'<w:t[^>]*>(.*?)</w:t>', p, flags=re.S))
    t = html.unescape(t).strip()
    if t:
        out.append(t)
# احذف السطر الأول إن كان عنوانًا مكررًا
body = []
for t in out:
    if len(t) < 60 and not t.endswith('.') and ('عقد' in t or re.match(r'^(البند|المادة|أولًا|ثانيًا|ثالثًا|رابعًا|خامسًا|سادسًا|سابعًا|ثامنًا|تاسعًا|عاشرًا)', t)):
        body.append('<h3>%s</h3>' % html.escape(t))
    else:
        body.append('<p>%s</p>' % html.escape(t))
CONTENT = '\n'.join(body)
PAGE = """<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>عقد إدارة حسابات التواصل الاجتماعي — نص كامل للقراءة | محامي عقود</title>
<meta name="description" content="نص عقد إدارة حسابات التواصل الاجتماعي كاملًا للقراءة: الصلاحيات، المحتوى، التقارير، السرية، والمدة. قراءة فقط.">
<link rel="canonical" href="%s/namadhij/social-media-management.html">
<meta name="robots" content="index,follow">
<link rel="stylesheet" href="%s/assets/css/style.css?v=20261225g">
<style>
.doc-wrap{max-width:860px;margin:0 auto;padding:26px 18px 70px}
.doc-top{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:18px;flex-wrap:wrap}
.doc-top a{color:#12263A;font-weight:700;text-decoration:none}
.doc-note{background:#F6F2EA;border:1px solid rgba(18,38,58,.1);border-radius:12px;padding:14px 16px;margin:0 0 22px;font-size:15px;line-height:1.8;color:#2C3A4E}
.doc-body p{font-size:16px;line-height:1.95;color:#1F2C3A;margin:0 0 10px}
.doc-body h3{font-size:19px;line-height:1.5;color:#12263A;margin:26px 0 10px;padding-top:10px;border-top:1px solid rgba(18,38,58,.1)}
.doc-body{padding-bottom:10px}
</style></head><body>
<div class="doc-wrap">
<div class="doc-top"><a href="%s/samples.html">→ كل النماذج</a><strong>عقد إدارة حسابات التواصل الاجتماعي</strong></div>
<p class="doc-note">هذا نص العقد كاملًا للقراءة فقط، بلا تحميل وبلا تعديل. لطلب نموذج مشابه لوقائعك: <a href="%s/contact.html">تواصل معنا</a>.</p>
<div class="doc-body">
%s
</div>
</div>
<nav class="ac-sections" aria-label="أقسام الموقع"><div class="wrap">
<a href="%s/explained/">الشرح القانوني</a><span class="ac-sep">·</span><a href="%s/articles/">المقالات</a><span class="ac-sep">·</span><a href="%s/clauses/">بنود العقود</a><span class="ac-sep">·</span><a href="%s/legal/">المكتبة القانونية</a><span class="ac-sep">·</span><a href="%s/map.html">خريطة الموقع</a></div></nav>
</body></html>""" % (B, B, B, B, CONTENT, B, B, B, B, B)
os.makedirs(os.path.join(ROOT, 'namadhij'), exist_ok=True)
open(os.path.join(ROOT, 'namadhij', 'social-media-management.html'), 'w', encoding='utf-8').write(PAGE)
print('page built, paras=%d' % len(out))
# ربط الكارت الأول في الرئيسية
IDX = os.path.join(ROOT, 'index.html')
s = open(IDX, encoding='utf-8').read(); o = s
s = s.replace('<article class="sample-card">\n                        <h3>عقد إدارة حسابات التواصل الاجتماعي</h3>',
              '<a class="sample-card" href="%s/namadhij/social-media-management.html">\n                        <h3>عقد إدارة حسابات التواصل الاجتماعي</h3>' % B)
s = s.replace('<div class="sample-meta">نموذج للقراءة · اطلب نموذجًا مشابهًا</div>\n                    </article>\n\n                    <article class="sample-card">\n                        <h3>عقد إيجار مكتب</h3>',
              '<div class="sample-meta">نموذج للقراءة · اطلب نموذجًا مشابهًا</div>\n                    </a>\n\n                    <article class="sample-card">\n                        <h3>عقد إيجار مكتب</h3>')
if s != o:
    open(IDX, 'w', encoding='utf-8').write(s)
    print('index card linked')
else:
    print('index card: no change')
# sitemap
SM = os.path.join(ROOT, 'sitemap.xml')
sm = open(SM, encoding='utf-8').read()
u = '%s/namadhij/social-media-management.html' % B
if u not in sm:
    sm = sm.replace('</urlset>', '  <url><loc>%s</loc><lastmod>2026-12-25</lastmod><priority>0.6</priority></url>\n</urlset>' % u)
    open(SM, 'w', encoding='utf-8').write(sm)
    print('sitemap added')
