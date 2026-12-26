# -*- coding: utf-8 -*-
"""استرجاع /hr-nosi-authorization.html من /explained/nosi-authorization.html — نفس النص، ترتيب أوضح."""
import os, re, glob, html, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://arabiccontracts.com'
SRC = 'explained/nosi-authorization.html'
DST = 'hr-nosi-authorization.html'
TITLE = 'تفويض التأمينات الاجتماعية: صيغة ونموذج مكتوب'
DESC = ('تفويض التأمينات الاجتماعية: إمتى تحتاجه، والعناصر التي تحسم الورقة — صفة المفوَّض والنطاق '
        'والمدة وحدود الاستلام وطريقة الإلغاء — وخطوات كتابته وأخطاء شائعة.')

s = open(os.path.join(ROOT, SRC), encoding='utf-8').read()

# العنوان والوصف والكانونيكال
s = re.sub(r'<title>.*?</title>', '<title>%s | محامي عقود</title>' % TITLE, s, count=1, flags=re.S)
s = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + DESC + m.group(2), s, count=1)
s = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + TITLE + m.group(2), s, count=1)
s = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + DESC + m.group(2), s, count=1)
s = re.sub(r'<link rel="canonical" href="[^"]*"', '<link rel="canonical" href="%s/%s"' % (B, DST), s, count=1)
s = re.sub(r'(<meta property="og:url" content=")[^"]*(")', lambda m: m.group(1) + '%s/%s' % (B, DST) + m.group(2), s, count=1)

# H1 + إجابة مباشرة + أيقونة
ICON = ('<div style="display:flex;gap:16px;align-items:flex-start;margin:18px 0 26px">'
        '<span aria-hidden="true" style="flex:0 0 auto;width:56px;height:56px;border-radius:14px;'
        'background:var(--gold-light,#F3E8D6);display:inline-flex;align-items:center;justify-content:center">'
        '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#8A6A32" stroke-width="1.7" '
        'stroke-linecap="round" stroke-linejoin="round"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/>'
        '<path d="M14 3v5h5"/><path d="M9 13h6M9 17h4"/></svg></span>'
        '<div><p style="margin:0 0 8px"><strong>تفويض التأمينات الاجتماعية</strong> ورقة تخوّل شخصًا التعامل مع '
        'مكتب التأمينات نيابة عن صاحب العمل: يقدّم مستندات، ويستلم إفادات، ويتابع ملف العاملين.</p>'
        '<p style="margin:0">الورقة لا تنقل المسؤولية: صاحب العمل يبقى مسؤولًا عن الاشتراك ودقة البيانات، '
        'والتفويض يمنح صلاحية التعامل لا صلاحية إسقاط حق.</p></div></div>')
m = re.search(r'<h1[^>]*>.*?</h1>', s, re.S)
if m:
    s = s[:m.end()] + ICON + s[m.end():]

# روابط داخلية أوضح
LINKS = ('\n<p class="related" style="margin:26px 0 0">اقرأ أيضًا: '
         '<a href="/explained/">فهرس الشرح القانوني</a> · '
         '<a href="/services/employment-contracts.html">عقود العمل</a> · '
         '<a href="/labor-law-14-2025/">قانون العمل ١٤ لسنة ٢٠٢٥</a></p>\n')
k = s.rfind('</main>')
if k > 0:
    s = s[:k] + LINKS + s[k:]

# Article JSON-LD
ART = {"@context": "https://schema.org", "@type": "Article",
       "headline": TITLE, "description": DESC, "inLanguage": "ar",
       "mainEntityOfPage": {"@type": "WebPage", "@id": "%s/%s" % (B, DST)},
       "author": {"@type": "Organization", "name": "محامي عقود"},
       "publisher": {"@type": "Organization", "name": "محامي عقود"}}
s = s.replace('</head>', '<script type="application/ld+json">%s</script>\n</head>' % json.dumps(ART, ensure_ascii=False), 1)

open(os.path.join(ROOT, DST), 'w', encoding='utf-8').write(s)
print('root page written:', DST, len(s))

# /explained/nosi-authorization.html -> تحويل للجذر
RED = """<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<title>%s</title>
<link rel="canonical" href="%s/%s">
<meta http-equiv="refresh" content="0; url=%s/%s">
<meta name="robots" content="noindex,follow">
</head><body><p>انتقل إلى <a href="%s/%s">%s</a>.</p>
<script>location.replace("%s/%s");</script></body></html>""" % (TITLE, B, DST, B, DST, B, DST, TITLE, B, DST)
open(os.path.join(ROOT, SRC), 'w', encoding='utf-8').write(RED)
print('source page -> redirect')

# sitemap
sp = os.path.join(ROOT, 'sitemap.xml')
sm = open(sp, encoding='utf-8').read()
sm = sm.replace('%s/%s' % (B, SRC), '%s/%s' % (B, DST))
if '%s/%s' % (B, DST) not in sm:
    sm = sm.replace('</urlset>', '<url><loc>%s/%s</loc></url>\n</urlset>' % (B, DST))
open(sp, 'w', encoding='utf-8').write(sm)
print('sitemap updated')

# روابط داخلية
n = 0
for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    if '/.git/' in p: continue
    t = open(p, encoding='utf-8').read()
    if '/explained/nosi-authorization.html' not in t:
        continue
    t2 = t.replace('/explained/nosi-authorization.html', '/hr-nosi-authorization.html')
    if t2 != t:
        open(p, 'w', encoding='utf-8').write(t2); n += 1
print('internal links updated in', n, 'pages')
