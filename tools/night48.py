# -*- coding: utf-8 -*-
"""إعادة بناء /document-file-cover.html من نص /explained/document-file-cover.html — lede واحد بدون تكرار."""
import os, re, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://arabiccontracts.com'
SRC = 'tools/seed/document-file-cover.src.html'
DST = 'document-file-cover.html'
TITLE = 'غلاف ملف مستندات: صيغة ونموذج مكتوب'
DESC = ('غلاف ملف مستندات: إيه اللي يمنع ضياع الورق وتنازع المسؤولية، والعناصر التي يجب أن تظهر عليه، '
        'وطريقة كتابته خطوة بخطوة، وأخطاء شائعة وأسئلة متكررة.')
LEAD = ('غلاف ملف مستندات هو الورقة التي تُفتح عليها الحافظة: بتقول إيه اللي جوّاها، ومين المسؤول عنها، '
        'وإمتى تُسلَّم. ووظيفته العملية إنه يمنع ضياع الورق وتنازع المسؤولية عند التسليم والاستلام.')

s = open(os.path.join(ROOT, SRC), encoding='utf-8').read()
s = re.sub(r'<title>.*?</title>', '<title>%s | محامي عقود</title>' % TITLE, s, count=1, flags=re.S)
s = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + DESC + m.group(2), s, count=1)
s = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + TITLE + m.group(2), s, count=1)
s = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + DESC + m.group(2), s, count=1)
s = re.sub(r'<link rel="canonical" href="[^"]*"', '<link rel="canonical" href="%s/%s"' % (B, DST), s, count=1)
s = re.sub(r'(<meta property="og:url" content=")[^"]*(")', lambda m: m.group(1) + '%s/%s' % (B, DST) + m.group(2), s, count=1)
s = s.replace('"headline": "شرح عقد بيع عقار"', '"headline": "%s"' % TITLE)
s = re.sub(r'"description": "شرح عقد بيع العقار[^"]*"', '"description": "%s"' % DESC, s)
s = s.replace('<span>/</span> عقد بيع عقار</div>', '<span>/</span> غلاف ملف مستندات</div>')
s = re.sub(r'<div class="cl-meta">.*?</div>',
           '<div class="cl-meta"><span class="cl-chip">النوع <b>غلاف حافظة</b></span>'
           '<span class="cl-chip">يُستخدم في <b>حفظ الملفات وتسليمها وتوثيق مسؤوليتها</b></span></div>',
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
            if txt.startswith('غلاف ملف مستندات'):
                return b[:m2.start()] + b[m2.end():], True
        return b, False
    body2, done = strip_first_dup(body)
    if done:
        s = s[:mp.start(1)] + body2 + s[mp.end(1):]
        print('removed duplicate body paragraph')

LINKS = ('\n<p class="related" style="margin:26px 0 0">اقرأ أيضًا: '
         '<a href="/explained/">فهرس الشرح القانوني</a> · '
         '<a href="/document-receipt-acknowledgment.html">إقرار استلام مستندات</a> · '
         '<a href="/hr-nosi-authorization.html">تفويض التأمينات الاجتماعية</a></p>\n')
k = s.rfind('</main>')
if k > 0 and 'class="related"' not in s:
    s = s[:k] + LINKS + s[k:]

open(os.path.join(ROOT, DST), 'w', encoding='utf-8').write(s)
print('rebuilt', DST, len(s))

# إزالة البذرة بعد الاستخدام حتى لا تكررها البوابة
_p = os.path.join(ROOT, SRC)
if os.path.exists(_p):
    os.remove(_p)
    print("seed removed")
