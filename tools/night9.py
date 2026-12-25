# -*- coding: utf-8 -*-
"""أسئلة AI المباشرة — الدفعة ١ (سؤال عقد العمل)."""
import os, re, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://arabiccontracts.com'
PAGE = os.path.join(ROOT, 'services', 'employment-contracts.html')
Q = 'كيف أصيغ عقد عمل لموظف في مصر؟'
A_HTML = ('<p>عقد العمل في مصر يُكتب قبل أول يوم عمل، ويحدد الأجر والمهام وساعات العمل والإجازات ومدة العقد وشروط الإنهاء، '
          'مراجَعًا على قانون العمل المصري الساري.</p>'
          '<p>البيانات التي لا يصح أن يخلو منها العقد:</p><ul>'
          '<li>بيانات الطرفين وصفة كل منهما، والمسمى الوظيفي والمهام مكتوبة بدقة بدلًا من أوصاف عامة.</li>'
          '<li>الأجر وطريقة دفعه، وساعات العمل والإجازات.</li>'
          '<li>مدة العقد: محدد المدة بشروط تجديد واضحة، أو غير محدد المدة، وما يرتبط بكل منهما عند الانتهاء.</li>'
          '<li>السرية والالتزامات المهنية، وشروط إنهاء العلاقة التعاقدية.</li></ul>'
          '<p>أشهر الأخطاء أن يُكتب الأجر أو ساعات العمل بصيغة غامضة، أو تُترك المهام عامة، فيصبح العقد بلا مرجع عند أول خلاف. '
          'راجع <a href="%s/services/employment-contracts/employment-contract-mistakes.html">أخطاء شائعة في عقود العمل</a> قبل التوقيع، '
          'وافصل الملاحق التشغيلية عن متن العقد كما في <a href="%s/services/employment-contracts/what-must-be-in-an-employment-contract.html">'
          'ما يجب أن يكون في عقد العمل</a>. وعند نهاية العلاقة راجع '
          '<a href="%s/services/employment-contracts/terminating-an-employment-contract.html">إنهاء عقد العمل</a> '
          'قبل أي إخطار كتابي.</p>' % (B, B, B))
A_TEXT = ('عقد العمل في مصر يُكتب قبل أول يوم عمل، ويحدد الأجر والمهام وساعات العمل والإجازات ومدة العقد وشروط الإنهاء، مراجَعًا على قانون العمل المصري الساري. '
          'البيانات التي لا يصح أن يخلو منها العقد: بيانات الطرفين وصفة كل منهما، والمسمى الوظيفي والمهام مكتوبة بدقة بدلًا من أوصاف عامة؛ '
          'الأجر وطريقة دفعه، وساعات العمل والإجازات؛ مدة العقد: محدد المدة بشروط تجديد واضحة، أو غير محدد المدة، وما يرتبط بكل منهما عند الانتهاء؛ '
          'السرية والالتزامات المهنية، وشروط إنهاء العلاقة التعاقدية. أشهر الأخطاء أن يُكتب الأجر أو ساعات العمل بصيغة غامضة، أو تُترك المهام عامة، فيصبح العقد بلا مرجع عند أول خلاف.')
s = open(PAGE, encoding='utf-8').read()
if Q in s:
    print('already present'); raise SystemExit
SEC = ('<section class="ac-qa" id="qa-direct"><h2>أسئلة وأجوبة مباشرة</h2>'
       '<h3>%s</h3>%s</section>\n' % (Q, A_HTML))
i = s.rfind('</main>')
if i < 0:
    i = s.rfind('</body>')
s = s[:i] + SEC + s[i:]
# FAQPage: أضف السؤال لنفس mainEntity
m = re.search(r'"@type"\s*:\s*"FAQPage"', s)
if m:
    j = s.find('"mainEntity"', m.end())
    k = s.find('[', j)
    entry = json.dumps({"@type": "Question", "name": Q,
                        "acceptedAnswer": {"@type": "Answer", "text": A_TEXT}}, ensure_ascii=False)
    s = s[:k + 1] + entry + ',' + s[k + 1:]
    print('schema appended')
else:
    print('NO FAQPage')
open(PAGE, 'w', encoding='utf-8').write(s)
print('section added, bytes=%d' % len(s.encode()))
CSSP = os.path.join(ROOT, 'assets', 'css', 'style.css')
c = open(CSSP, encoding='utf-8').read()
ADD = '''
/* ac-qa 2026-12-25: أسئلة وأجوبة مباشرة */
.ac-qa{margin:34px 0 10px;padding:22px 0 6px;border-top:1px solid rgba(18,38,58,.12)}
.ac-qa h2{font-size:24px;margin:0 0 14px}
.ac-qa h3{font-size:19px;margin:18px 0 8px;color:#12263A}
.ac-qa p,.ac-qa li{font-size:16px;line-height:1.9;color:#2C3A4E}
.ac-qa ul{padding-inline-start:22px;margin:8px 0 12px}
.ac-qa a{color:#1F4E79;text-decoration:underline}
'''
if 'ac-qa 2026-12-25' not in c:
    open(CSSP, 'w', encoding='utf-8').write(c.rstrip() + ADD)
    print('css added')
