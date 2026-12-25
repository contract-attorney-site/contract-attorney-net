# -*- coding: utf-8 -*-
"""أسئلة AI — سؤال ١٠ + إزالة أرقام غير معتمدة من صفحة التعريف."""
import os, re, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://arabiccontracts.com'

P = os.path.join(ROOT, 'lawyer', 'index.html')
s = open(P, encoding='utf-8').read(); o = s
for n in ('٤٩٦', '٢٢٦', '٢٩٧'):
    s = re.sub(r'\s*<li>\s*<b>%s</b>\s*<small>[^<]*</small>\s*</li>' % n, '', s)
if s != o:
    open(P, 'w', encoding='utf-8').write(s)
    print('lawyer rail cleaned; remaining:', [n for n in ('٤٩٦','٢٢٦','٢٩٧') if n in s])
else:
    print('no match')

Q = 'كيف أحمي فكرتي قبل الشراكة؟'
AH = ('<p>احمِ فكرتك باتفاقية قبل أن تشرحها، وبإفصاح تدريجي: ابدأ بالحد الذي يكفي لتقييم الجدوى، ثم زد التفاصيل بعد توقيع المذكرة.</p>'
      '<p>البنود التي تحمي فعليًا:</p><ul>'
      '<li><strong>تعريف ما يُعد سرًا:</strong> المذكرة تحمي ما تكتبه وتقوله، لا الفكرة المجردة في ذهنك — فحدد الجزء الذي يمكن نسخه بمجرد قراءته.</li>'
      '<li><strong>غرض الاستخدام:</strong> التفاوض فقط، لا التنفيذ ولا العرض على طرف ثالث.</li>'
      '<li><strong>المدة والاستثناءات:</strong> مدة الالتزام بعد انتهاء المحادثات، وما يخرج من السرية صراحةً.</li>'
      '<li><strong>ما يحدث عند انتهاء التفاوض:</strong> رد المستندات، والتوقف عن الاستخدام، وعدم إلزام المذكرة بالشراكة.</li></ul>'
      '<p>التفصيل في <a href="%s/services/mou/protecting-your-idea-before-partnership.html">حماية الفكرة في مذكرة التفاهم</a>، '
      'وأخطاء الصياغة في <a href="%s/services/mou/mou-common-mistakes.html">أخطاء شائعة في مذكرات التفاهم</a>، '
      'والفرق بين الوثيقتين في <a href="%s/services/mou/mou-vs-contract.html">مذكرة تفاهم أم عقد</a>.</p>' % (B, B, B))
AT = ('احمِ فكرتك باتفاقية قبل أن تشرحها، وبإفصاح تدريجي: ابدأ بالحد الذي يكفي لتقييم الجدوى، ثم زد التفاصيل بعد توقيع المذكرة. '
      'البنود التي تحمي فعليًا: تعريف ما يُعد سرًا — المذكرة تحمي ما تكتبه وتقوله لا الفكرة المجردة، فحدد الجزء الذي يمكن نسخه بمجرد قراءته؛ '
      'غرض الاستخدام — التفاوض فقط؛ المدة والاستثناءات — مدة الالتزام بعد انتهاء المحادثات وما يخرج من السرية صراحةً؛ '
      'ما يحدث عند انتهاء التفاوض — رد المستندات والتوقف عن الاستخدام وعدم إلزام المذكرة بالشراكة.')
PAGE = os.path.join(ROOT, 'services', 'mou', 'protecting-your-idea-before-partnership.html')
s = open(PAGE, encoding='utf-8').read()
if Q not in s:
    sec = '<section class="ac-qa" id="qa-direct"><h2>أسئلة وأجوبة مباشرة</h2><h3>%s</h3>%s</section>\n' % (Q, AH)
    i = s.rfind('</main>')
    if i < 0:
        i = s.rfind('</body>')
    s = s[:i] + sec + s[i:]
    m = re.search(r'"@type"\s*:\s*"FAQPage"', s)
    if m:
        j = s.find('"mainEntity"', m.end()); k = s.find('[', j)
        entry = json.dumps({"@type": "Question", "name": Q,
                            "acceptedAnswer": {"@type": "Answer", "text": AT}}, ensure_ascii=False)
        s = s[:k + 1] + entry + ',' + s[k + 1:]
    open(PAGE, 'w', encoding='utf-8').write(s)
    print('qa10 added')
else:
    print('qa10 already')
