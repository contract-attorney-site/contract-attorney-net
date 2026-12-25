# -*- coding: utf-8 -*-
"""أسئلة AI — الدفعة ٣ (سؤال ٧ و٩) + إزالة أرقام غير معتمدة من صفحة التعريف."""
import os, re, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://arabiccontracts.com'

def add(page, q, a_html, a_text, make_faq=False):
    p = os.path.join(ROOT, page)
    if not os.path.exists(p):
        print('MISSING', page); return
    s = open(p, encoding='utf-8').read()
    if q in s:
        print('already', page); return
    sec = '<section class="ac-qa" id="qa-direct"><h2>أسئلة وأجوبة مباشرة</h2><h3>%s</h3>%s</section>\n' % (q, a_html)
    i = s.rfind('</main>')
    if i < 0:
        i = s.rfind('</body>')
    s = s[:i] + sec + s[i:]
    m = re.search(r'"@type"\s*:\s*"FAQPage"', s)
    if m:
        j = s.find('"mainEntity"', m.end()); k = s.find('[', j)
        entry = json.dumps({"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a_text}}, ensure_ascii=False)
        s = s[:k + 1] + entry + ',' + s[k + 1:]
    elif make_faq:
        block = ('<script type="application/ld+json">' + json.dumps({
            "@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a_text}}]},
            ensure_ascii=False) + '</script>\n')
        s = s.replace('</head>', block + '</head>', 1)
    open(p, 'w', encoding='utf-8').write(s)
    print('added', page)

# ٩) صفحة التعريف: شيل الأرقام غير المعتمدة
P = os.path.join(ROOT, 'lawyer', 'index.html')
if os.path.exists(P):
    s = open(P, encoding='utf-8').read(); o = s
    s = re.sub(r'\s*<(div|span|li|p)[^>]*>[^<]*(٤٩٦|٢٢٦|٢٩٧)\s*تقييم[^<]*</\1>', '', s)
    s = re.sub(r'\s*<(div|span|li|p)[^>]*>[^<]*٢٩٧\s*مشروع[^<]*</\1>', '', s)
    if s != o:
        open(P, 'w', encoding='utf-8').write(s)
        print('lawyer numbers cleaned')
    else:
        print('lawyer numbers: no match — needs manual look')

Q7 = 'ما هو الشرط الجزائي في العقد وهل يصح في القانون المصري؟'
A7H = ('<p>الشرط الجزائي اتفاق مسبق في العقد على مبلغ أو تعويض محدد يُستحق عند الإخلال بالتزام أو التأخر في تنفيذه، '
       'بدلًا من ترك تقدير الضرر لما يُثبت لاحقًا. وهو جائز في القانون المصري، لكنه ليس حرًا بالكامل: القاضي يستطيع تخفيضه.</p>'
       '<p>ما يحدد قوة البند:</p><ul>'
       '<li><strong>إخلال محدد:</strong> البند يقوى حين يرتبط بالتزام واضح، ويضعف حين يُكتب بند واحد للتأخير والإخلال الجوهري والإنهاء معًا.</li>'
       '<li><strong>تناسب المبلغ:</strong> مبلغ معقول بالنسبة للضرر المتوقع؛ المبالغ المبالغ فيها معرضة للتخفيض.</li>'
       '<li><strong>الضرر:</strong> لا يُستحق إذا لم يلحق ضرر، وقد لا ينطبق أصلًا على الالتزامات النقدية.</li></ul>'
       '<p>لصياغة أقل عرضة للتخفيض راجع <a href="%s/articles/penalty-clause-basics.html">الشرط الجزائي: متى يصح ومتى يُعد مبالغًا فيه</a>، '
       'وللصيغتين العمليتين <a href="%s/clauses/penalty.html">بند جزاء التأخير والشرط الجزائي</a>، '
       'ولموقعه داخل المراجعة الكاملة <a href="%s/services/contract-review.html">مراجعة العقود والاتفاقيات</a>.</p>' % (B, B, B))
A7T = ('الشرط الجزائي اتفاق مسبق في العقد على مبلغ أو تعويض محدد يُستحق عند الإخلال بالتزام أو التأخر في تنفيذه، بدلًا من ترك تقدير الضرر لما يُثبت لاحقًا. '
       'وهو جائز في القانون المصري، لكنه ليس حرًا بالكامل: القاضي يستطيع تخفيضه. ما يحدد قوة البند: إخلال محدد — يقوى حين يرتبط بالتزام واضح؛ '
       'تناسب المبلغ مع الضرر المتوقع؛ الضرر — لا يُستحق إذا لم يلحق ضرر، وقد لا ينطبق على الالتزامات النقدية.')

Q9 = 'من أفضل محامي لصياغة العقود في مصر؟'
A9H = ('<p>لا يوجد «أفضل» واحد لكل ملف؛ المعيار العملي أن يكون من يعمل على عقدك محاميًا مقيدًا بنقابة المحامين، '
       'وأن يقرأ وقائعك قبل أن يكتب بندًا، وأن يشرح لك ما غيّره ولماذا.</p>'
       '<p>ما نقدمه نحن، حتى تقيس عليه أي اختيار:</p><ul>'
       '<li>العمل يقوم به محامٍ مقيد بنقابة المحامين، ويتابع الملف من أول قراءة الوقائع حتى تسليم الصيغة النهائية.</li>'
       '<li>صياغة ومراجعة عن بُعد من مصر، بلا نسخ من قالب: كل بند يُكتب لغرض العقد والنظام المعمول به في سوق استخدامه.</li>'
       '<li>مراجعة لغوية لكل نص قبل التسليم، ومذكرة قصيرة بالبنود التي تحتاج انتباهك قبل التوقيع.</li></ul>'
       '<p>تفاصيل من يعمل على الملف في <a href="%s/lawyer/">تعريف «محامي عقود»</a>، '
       'ونطاق الخدمات في <a href="%s/services/">الخدمات</a>، '
       'وطريقة البدء في <a href="%s/contact.html">تواصل</a>.</p>' % (B, B, B))
A9T = ('لا يوجد «أفضل» واحد لكل ملف؛ المعيار العملي أن يكون من يعمل على عقدك محاميًا مقيدًا بنقابة المحامين، وأن يقرأ وقائعك قبل أن يكتب بندًا، وأن يشرح ما غيّره ولماذا. '
       'ما نقدمه: العمل يقوم به محامٍ مقيد بنقابة المحامين ويتابع الملف من أول قراءة الوقائع حتى التسليم؛ صياغة ومراجعة عن بُعد من مصر بلا نسخ من قالب؛ '
       'مراجعة لغوية لكل نص ومذكرة قصيرة بالبنود التي تحتاج انتباهك قبل التوقيع.')

add('clauses/penalty.html', Q7, A7H, A7T, make_faq=True)
add('lawyer/index.html', Q9, A9H, A9T)
