# -*- coding: utf-8 -*-
"""إصلاح صفحة تفويض التأمينات: إزالة تلوث نص «عقد بيع عقار» وبناء المسار الجذري."""
import os, re, json, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://arabiccontracts.com'
SRC = 'tools/seed/nosi-authorization.src.html'
DST = 'hr-nosi-authorization.html'
TITLE = 'تفويض التأمينات الاجتماعية: صيغة ونموذج مكتوب'
DESC = ('تفويض التأمينات الاجتماعية: إمتى تحتاجه، والعناصر التي تحسم الورقة — صفة المفوَّض والنطاق '
        'والمدة وحدود الاستلام وطريقة الإلغاء — وخطوات كتابته وأخطاء شائعة.')

s = open(os.path.join(ROOT, SRC), encoding='utf-8').read()

# ١) إزالة التلوث: العنوان/الوصف/الكانونيكال
s = re.sub(r'<title>.*?</title>', '<title>%s | محامي عقود</title>' % TITLE, s, count=1, flags=re.S)
s = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + DESC + m.group(2), s, count=1)
s = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + TITLE + m.group(2), s, count=1)
s = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + DESC + m.group(2), s, count=1)
s = re.sub(r'<link rel="canonical" href="[^"]*"', '<link rel="canonical" href="%s/%s"' % (B, DST), s, count=1)
s = re.sub(r'(<meta property="og:url" content=")[^"]*(")', lambda m: m.group(1) + '%s/%s' % (B, DST) + m.group(2), s, count=1)

# ٢) الـJSON-LD بتاع المقال كان عنوانه «شرح عقد بيع عقار»
s = s.replace('"headline": "شرح عقد بيع عقار"', '"headline": "%s"' % TITLE)
s = re.sub(r'"description": "شرح عقد بيع العقار[^"]*"', '"description": "%s"' % DESC, s)

# ٣) الـbreadcrumb والتشيبس
s = s.replace('<span>/</span> عقد بيع عقار</div>', '<span>/</span> تفويض التأمينات الاجتماعية</div>')
s = re.sub(r'<div class="cl-meta">.*?</div>',
           '<div class="cl-meta"><span class="cl-chip">النوع <b>تفويض تعامل</b></span>'
           '<span class="cl-chip">يُستخدم في <b>تقديم مستندات واستلام إفادات ومتابعة ملف العاملين</b></span></div>',
           s, count=1, flags=re.S)

# ٤) الـlede كان نص عقد بيع عقار — نستبدله بأول فقرة من متن الصفحة نفسها
m_body = re.search(r'<main[^>]*>(.*?)</main>', s, re.S)
first_p = re.search(r'<p[^>]*>(.*?)</p>', m_body.group(1), re.S) if m_body else None
if first_p:
    lede_text = re.sub(r'<[^>]+>', '', first_p.group(1)).strip()
    s = re.sub(r'<p class="cl-lede">.*?</p>', '<p class="cl-lede">%s</p>' % lede_text, s, count=1, flags=re.S)

# ٥) الإجابة المباشرة + الأيقونة بعد H1
ICON = ('<div style="display:flex;gap:16px;align-items:flex-start;margin:18px 0 26px">'
        '<span aria-hidden="true" style="flex:0 0 auto;width:56px;height:56px;border-radius:14px;'
        'background:var(--gold-light,#F3E8D6);display:inline-flex;align-items:center;justify-content:center">'
        '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#8A6A32" stroke-width="1.7" '
        'stroke-linecap="round" stroke-linejoin="round" role="img" aria-label="مستند">'
        '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/>'
        '<path d="M14 3v5h5"/><path d="M9 13h6M9 17h4"/></svg></span>'
        '<div><p style="margin:0 0 8px"><strong>تفويض التأمينات الاجتماعية</strong> ورقة تخوّل شخصًا التعامل مع '
        'مكتب التأمينات نيابة عن صاحب العمل: يقدّم مستندات، ويستلم إفادات، ويتابع ملف العاملين.</p>'
        '<p style="margin:0">الورقة لا تنقل المسؤولية: صاحب العمل يبقى مسؤولًا عن الاشتراك ودقة البيانات، '
        'والتفويض يمنح صلاحية التعامل لا صلاحية إسقاط حق.</p></div></div>')
m = re.search(r'<h1[^>]*>.*?</h1>', s, re.S)
if m and 'تفويض التأمينات الاجتماعية</strong>' not in s:
    s = s[:m.end()] + ICON + s[m.end():]

# ٥ب) شيل الفقرة المكررة في المتن (نفس نص المقدمة/الإجابة المباشرة)
if first_p:
    dup = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', first_p.group(1))).strip())[:80]
    mp = re.search(r'<main[^>]*>(.*?)</main>', s, re.S)
    if mp and dup:
        body = mp.group(1)
        body2 = re.sub(r'<p[^>]*>\s*' + re.escape(first_p.group(1)[:120]) + r'.*?</p>', '', body, count=1, flags=re.S)
        if body2 != body:
            s = s[:mp.start(1)] + body2 + s[mp.end(1):]
            print('deduped body paragraph')

# ٦) روابط داخلية
LINKS = ('\n<p class="related" style="margin:26px 0 0">اقرأ أيضًا: '
         '<a href="/explained/">فهرس الشرح القانوني</a> · '
         '<a href="/services/employment-contracts.html">عقود العمل</a> · '
         '<a href="/labor-law-14-2025/">قانون العمل ١٤ لسنة ٢٠٢٥</a></p>\n')
k = s.rfind('</main>')
if k > 0 and 'class="related"' not in s:
    s = s[:k] + LINKS + s[k:]

open(os.path.join(ROOT, DST), 'w', encoding='utf-8').write(s)
print('root rebuilt:', DST, len(s), '| property text left:', s.count('عقد بيع عقار'))
