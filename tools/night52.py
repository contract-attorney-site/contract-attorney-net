# -*- coding: utf-8 -*-
"""إعادة بناء /document-receipt-acknowledgment.html + تحويل المصدر + الخريطة + الروابط الداخلية."""
import os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://arabiccontracts.com'
SRC = 'tools/seed/document-receipt-acknowledgment.src.html'
DST = 'document-receipt-acknowledgment.html'
TITLE = 'إقرار استلام مستندات: صيغة ونموذج مكتوب'
DESC = ('إقرار استلام مستندات: إمتى يبقى سندًا معتمدًا، وإيه اللي لازم يتكتب فيه من نوع الأوراق وعددها وتاريخها، '
        'وخطوات تحريره، وأخطاء شائعة وأسئلة متكررة.')
LEAD = ('إقرار استلام مستندات هو سطر الإثبات في أي ملف: مين استلم، وإيه الأوراق اللي استلمها، وامتى. '
        'والدقة في تعداد الأوراق هي اللي بتحوّله من ورقة شكلية إلى سند يُعتمد عليه.')

s = open(os.path.join(ROOT, SRC), encoding='utf-8').read()
s = re.sub(r'<title>.*?</title>', '<title>%s | محامي عقود</title>' % TITLE, s, count=1, flags=re.S)
s = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + DESC + m.group(2), s, count=1)
s = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + TITLE + m.group(2), s, count=1)
s = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + DESC + m.group(2), s, count=1)
s = re.sub(r'<link rel="canonical" href="[^"]*"', '<link rel="canonical" href="%s/%s"' % (B, DST), s, count=1)
s = re.sub(r'(<meta property="og:url" content=")[^"]*(")', lambda m: m.group(1) + '%s/%s' % (B, DST) + m.group(2), s, count=1)
s = s.replace('"headline": "شرح عقد بيع عقار"', '"headline": "%s"' % TITLE)
s = re.sub(r'"description": "شرح عقد بيع العقار[^"]*"', '"description": "%s"' % DESC, s)
s = s.replace('<span>/</span> عقد بيع عقار</div>', '<span>/</span> إقرار استلام مستندات</div>')
s = re.sub(r'<div class="cl-meta">.*?</div>',
           '<div class="cl-meta"><span class="cl-chip">النوع <b>إقرار استلام</b></span>'
           '<span class="cl-chip">يُستخدم في <b>تسليم الأوراق وإثبات وصولها</b></span></div>',
           s, count=1, flags=re.S)

# الـlede الوحيد بجانب الأيقونة
s = re.sub(r'<p class="cl-lede">.*?</p>', '', s, count=1, flags=re.S)
ICON = ('<div style="display:flex;gap:16px;align-items:flex-start;margin:18px 0 26px">'
        '<span aria-hidden="true" style="flex:0 0 auto;width:56px;height:56px;border-radius:14px;'
        'background:var(--gold-light,#F3E8D6);display:inline-flex;align-items:center;justify-content:center">'
        '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#8A6A32" stroke-width="1.7" '
        'stroke-linecap="round" stroke-linejoin="round" role="img" aria-label="إقرار">'
        '<path d="M9 11l3 3 7-7"/><path d="M20 12v7a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h9"/></svg></span>'
        '<p style="margin:0"><strong>%s</strong></p></div>') % LEAD
m = re.search(r'<h1[^>]*>.*?</h1>', s, re.S)
if m:
    s = s[:m.end()] + ICON + s[m.end():]

LINKS = ('\n<p class="related" style="margin:26px 0 0">اقرأ أيضًا: '
         '<a href="/explained/">فهرس الشرح القانوني</a> · '
         '<a href="/document-file-cover.html">غلاف ملف مستندات</a> · '
         '<a href="/hr-nosi-authorization.html">تفويض التأمينات الاجتماعية</a></p>\n')
k = s.rfind('</main>')
if k > 0 and 'class="related"' not in s:
    s = s[:k] + LINKS + s[k:]

open(os.path.join(ROOT, DST), 'w', encoding='utf-8').write(s)
print('rebuilt', DST, len(s))

# المصدر -> تحويل
stub = ('<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">\n'
        '<title>%s</title>\n<link rel="canonical" href="%s/%s">\n'
        '<meta http-equiv="refresh" content="0; url=%s/%s">\n'
        '<meta name="robots" content="noindex,follow">\n</head><body><p>انتقل إلى '
        '<a href="%s/%s">%s</a>.</p>\n<script>location.replace("%s/%s");</script></body></html>\n'
        ) % (TITLE, B, DST, B, DST, B, DST, TITLE, B, DST)
open(os.path.join(ROOT, 'explained', DST), 'w', encoding='utf-8').write(stub)
print('source -> redirect')

# الخريطة
sm = os.path.join(ROOT, 'sitemap.xml')
x = open(sm, encoding='utf-8').read()
NEW = B + '/' + DST
if NEW not in x:
    x = x.replace(B + '/explained/' + DST, NEW)
    open(sm, 'w', encoding='utf-8').write(x)
    print('sitemap updated')

# الروابط الداخلية
n = 0
for f in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    if '/.git/' in f or f.endswith('explained/' + DST):
        continue
    t = open(f, encoding='utf-8').read()
    if 'explained/' + DST.replace('.html', '') not in t:
        continue
    t2 = t.replace(B + '/explained/' + DST, NEW).replace('/explained/' + DST, '/' + DST)
    if t2 != t:
        open(f, 'w', encoding='utf-8').write(t2); n += 1
print('links repointed in', n, 'pages')

_p = os.path.join(ROOT, SRC)
if os.path.exists(_p):
    os.remove(_p); print('seed removed')
