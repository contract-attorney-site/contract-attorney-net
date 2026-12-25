# -*- coding: utf-8 -*-
"""توحيد الهيدر في كل الصفحات: لوجو شفاف واحد بلا تكرار اسم."""
import os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://arabiccontracts.com'
IMG = ('<img src="%s/assets/img/logo-horizontal-header.svg" alt="شعار محامي عقود" width="180" height="60" '
       'loading="eager" decoding="async">' % B)
n = {'brand': 0}
for p in glob.glob(ROOT + '/**/*.html', recursive=True):
    rel = os.path.relpath(p, ROOT)
    if rel.startswith('assets/') or rel.startswith('.git'):
        continue
    s = open(p, encoding='utf-8').read(); o = s
    m = re.search(r'<a class="brand"[^>]*>.*?</a>', s, flags=re.S)
    if m:
        blk = m.group(0)
        new = re.sub(r'<img[^>]*>', IMG, blk, count=1)
        new = new.replace('<span class="brand-name">محامي عقود</span>',
                          '<span class="sr-only">محامي عقود</span>')
        if new != blk:
            s = s[:m.start()] + new + s[m.end():]
            n['brand'] += 1
    if s != o:
        open(p, 'w', encoding='utf-8').write(s)
print('brand_fixed=%d' % n['brand'])


# ===== سؤال AI رقم ٢: مذكرة التفاهم أم العقد =====
import json as _json
B2 = 'https://arabiccontracts.com'
P2 = os.path.join(ROOT, 'services', 'mou', 'mou-vs-contract.html')
Q2 = 'ما الفرق بين مذكرة التفاهم والعقد؟'
A2H = ('<p>مذكرة التفاهم توثق نية التعاون وغالبًا غير ملزمة إلا في بنود محددة كالسرية، '
       'أما العقد فينشئ التزامات متبادلة قابلة للتنفيذ. القاعدة العملية: إذا كان العمل سيبدأ فعليًا الآن فأنت تحتاج عقدًا، '
       'وإذا كنت ما زلت تحدد النطاق فأنت تحتاج مذكرة.</p>'
       '<p>الفروق التي تحدد الاختيار:</p><ul>'
       '<li><strong>الإلزام:</strong> المذكرة تحدد نية، والعقد يحدد التزامًا — ولهذا يُكتب بند صريح يقول ما هو ملزم وما هو غير ملزم.</li>'
       '<li><strong>النطاق:</strong> المذكرة تصلح لنطاق لم يُحسم بعد، والعقد يحتاج نطاقًا محددًا: ماذا وكم ومتى وبأي مقابل.</li>'
       '<li><strong>المدة:</strong> المذكرة قصيرة تنتهي بتوقيع العقد أو بانتهاء مدتها، والعقد مدة تنفيذ فعلية.</li>'
       '<li><strong>المقابل المالي:</strong> المذكرة لا تتضمن عادة مقابلًا؛ إذا ظهر مقابل فأنت عمليًا في نطاق عقد.</li></ul>'
       '<p>قبل أن تختار، راجع <a href="%s/services/mou/mou-common-mistakes.html">أخطاء شائعة في مذكرات التفاهم</a> '
       'لأن أكثر المذكرات تُكتب بصياغة ملزمة بلا قصد. وإذا كانت المذكرة ستُوقَّع قبل مشاركة فكرة أو بيانات، ابدأ بـ'
       '<a href="%s/services/mou/protecting-your-idea-before-partnership.html">حماية فكرتك قبل الشراكة</a>. '
       'وصفحة <a href="%s/services/mou.html">صياغة مذكرة تفاهم بين الشركات</a> توضح ما نضيفه عادةً من بنود.</p>' % (B2, B2, B2))
A2T = ('مذكرة التفاهم توثق نية التعاون وغالبًا غير ملزمة إلا في بنود محددة كالسرية، أما العقد فينشئ التزامات متبادلة قابلة للتنفيذ. '
       'القاعدة العملية: إذا كان العمل سيبدأ فعليًا الآن فأنت تحتاج عقدًا، وإذا كنت ما زلت تحدد النطاق فأنت تحتاج مذكرة. '
       'الفروق: الإلزام — المذكرة تحدد نية والعقد يحدد التزامًا، ولهذا يُكتب بند صريح يقول ما هو ملزم وما هو غير ملزم؛ '
       'النطاق — المذكرة تصلح لنطاق لم يُحسم بعد والعقد يحتاج نطاقًا محددًا؛ المدة — المذكرة قصيرة تنتهي بتوقيع العقد أو بانتهاء مدتها؛ '
       'المقابل المالي — المذكرة لا تتضمن عادة مقابلًا، وإذا ظهر مقابل فأنت في نطاق عقد.')
if os.path.exists(P2):
    t = open(P2, encoding='utf-8').read()
    if Q2 not in t:
        sec = ('<section class="ac-qa" id="qa-direct"><h2>أسئلة وأجوبة مباشرة</h2><h3>%s</h3>%s</section>\n' % (Q2, A2H))
        i = t.rfind('</main>')
        if i < 0:
            i = t.rfind('</body>')
        t = t[:i] + sec + t[i:]
        mm = re.search(r'"@type"\s*:\s*"FAQPage"', t)
        if mm:
            j = t.find('"mainEntity"', mm.end()); k = t.find('[', j)
            entry = _json.dumps({"@type": "Question", "name": Q2,
                                 "acceptedAnswer": {"@type": "Answer", "text": A2T}}, ensure_ascii=False)
            t = t[:k + 1] + entry + ',' + t[k + 1:]
            print('qa2 schema appended')
        open(P2, 'w', encoding='utf-8').write(t)
        print('qa2 added')
    else:
        print('qa2 already present')
