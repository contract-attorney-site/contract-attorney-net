# -*- coding: utf-8 -*-
"""إعادة بناء /hr-nosi-authorization.html: lede واحد بجانب الأيقونة، والمتن يبدأ من الفقرة التالية."""
import os, re, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://arabiccontracts.com'
SRC = 'tools/seed/nosi-authorization.src.html'
DST = 'hr-nosi-authorization.html'
TITLE = 'تفويض التأمينات الاجتماعية: صيغة ونموذج مكتوب'
DESC = ('تفويض التأمينات الاجتماعية: إمتى تحتاجه، والعناصر التي تحسم الورقة — صفة المفوَّض والنطاق '
        'والمدة وحدود الاستلام وطريقة الإلغاء — وخطوات كتابته وأخطاء شائعة.')
LEAD = ('تفويض التأمينات الاجتماعية ورقة تخوّل شخصًا التعامل مع مكتب التأمينات نيابة عن صاحب العمل: '
        'يقدّم مستندات، ويستلم إفادات، ويتابع ملف العاملين. والورقة لا تنقل المسؤولية: صاحب العمل يبقى '
        'مسؤولًا عن الاشتراك ودقة البيانات، والتفويض يمنح صلاحية التعامل لا صلاحية إسقاط حق.')

s = open(os.path.join(ROOT, SRC), encoding='utf-8').read()
s = re.sub(r'<title>.*?</title>', '<title>%s | محامي عقود</title>' % TITLE, s, count=1, flags=re.S)
s = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + DESC + m.group(2), s, count=1)
s = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + TITLE + m.group(2), s, count=1)
s = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + DESC + m.group(2), s, count=1)
s = re.sub(r'<link rel="canonical" href="[^"]*"', '<link rel="canonical" href="%s/%s"' % (B, DST), s, count=1)
s = re.sub(r'(<meta property="og:url" content=")[^"]*(")', lambda m: m.group(1) + '%s/%s' % (B, DST) + m.group(2), s, count=1)
s = s.replace('"headline": "شرح عقد بيع عقار"', '"headline": "%s"' % TITLE)
s = re.sub(r'"description": "شرح عقد بيع العقار[^"]*"', '"description": "%s"' % DESC, s)
s = s.replace('<span>/</span> عقد بيع عقار</div>', '<span>/</span> تفويض التأمينات الاجتماعية</div>')
s = re.sub(r'<div class="cl-meta">.*?</div>',
           '<div class="cl-meta"><span class="cl-chip">النوع <b>تفويض تعامل</b></span>'
           '<span class="cl-chip">يُستخدم في <b>تقديم مستندات واستلام إفادات ومتابعة ملف العاملين</b></span></div>',
           s, count=1, flags=re.S)

# الـlede: واحد فقط بجانب الأيقونة
s = re.sub(r'<p class="cl-lede">.*?</p>', '', s, count=1, flags=re.S)
ICON = ('<div style="display:flex;gap:16px;align-items:flex-start;margin:18px 0 26px">'
        '<span aria-hidden="true" style="flex:0 0 auto;width:56px;height:56px;border-radius:14px;'
        'background:var(--gold-light,#F3E8D6);display:inline-flex;align-items:center;justify-content:center">'
        '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#8A6A32" stroke-width="1.7" '
        'stroke-linecap="round" stroke-linejoin="round" role="img" aria-label="مستند">'
        '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/>'
        '<path d="M14 3v5h5"/><path d="M9 13h6M9 17h4"/></svg></span>'
        '<p style="margin:0"><strong>%s</strong></p></div>') % LEAD
m = re.search(r'<h1[^>]*>.*?</h1>', s, re.S)
if m:
    s = s[:m.end()] + ICON + s[m.end():]

# المتن: احذف أول فقرة (تكرار الـlede)
mp = re.search(r'<main[^>]*>(.*?)</main>', s, re.S)
if mp:
    body = mp.group(1)
    def strip_first_dup(b):
        for m2 in re.finditer(r'<p\b[^>]*>.*?</p>', b, re.S):
            txt = re.sub(r'<[^>]+>', '', m2.group(0)).strip()
            if txt.startswith('تفويض التأمينات الاجتماعية ورقة'):
                return b[:m2.start()] + b[m2.end():], True
        return b, False
    body2, done = strip_first_dup(body)
    if done:
        s = s[:mp.start(1)] + body2 + s[mp.end(1):]
        print('removed duplicate body paragraph')

LINKS = ('\n<p class="related" style="margin:26px 0 0">اقرأ أيضًا: '
         '<a href="/explained/">فهرس الشرح القانوني</a> · '
         '<a href="/services/employment-contracts.html">عقود العمل</a> · '
         '<a href="/labor-law-14-2025/">قانون العمل ١٤ لسنة ٢٠٢٥</a></p>\n')
k = s.rfind('</main>')
if k > 0 and 'class="related"' not in s:
    s = s[:k] + LINKS + s[k:]

open(os.path.join(ROOT, DST), 'w', encoding='utf-8').write(s)
print('rebuilt', DST, len(s))
