import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'contracts')
os.makedirs(OUT, exist_ok=True)

DATE_FIND = "مدينة ........................ بتاريخ ........ / ........ / ............"
DATE_REPL = "مدينة {{city}} بتاريخ {{today}}"


def cells(sig, final):
    return [
        [0, 1, 1, "{{p1}}"],
        [0, 1, 2, "{{p2}}"],
        [1, 1, 1, "{{today}}"],
        [2, 1, 1, "{{p1}}"],
        [3, 1, 1, "{{p2}}"],
        [sig, 1, 0, "الاسم: {{p1}}"],
        [sig, 1, 1, "الاسم: {{p2}}"],
        [final, 2, 0, "الاسم: {{p1}}   التاريخ: {{today}}"],
        [final, 2, 1, "الاسم: {{p2}}   التاريخ: {{today}}"],
    ]


CONTRACTS = [
    {
        "id": "commercial-lease", "title": "عقد إيجار تجاري", "fileBase": "عقد إيجار تجاري",
        "source": "files/commercial-lease.docx",
        "p1q": ("اسم المؤجر", "صاحب العين المؤجرة، كما في السجل التجاري أو البطاقة."),
        "p2q": ("اسم المستأجر", "الشخص أو الشركة التي تستأجر العين."),
        "third": ("وصف العين المؤجرة", "العنوان والمساحة والنشاط المتفق عليه. يظهر في غلاف الملف."),
        "amount": ("قيمة الأجرة", "إجمالي الأجرة بالأرقام فقط. العملة تبقى فراغًا تكتبه أنت."),
        "dur": ("مدة الإيجار بالأشهر", "12"),
        "cover": {"p1": "{{p1}}", "p2": "{{p2}}", "line": "العين المؤجرة: {{property}} — تاريخ التحرير: {{today}}"},
        "text": [
            [DATE_FIND, DATE_REPL],
            ["مدة الإجارة........ (........) تبدأ من تاريخ........ (........) وتنتهي في........ (........) ما لم تُجدد",
             "مدة الإجارة {{durWords}} تبدأ من تاريخ {{startDate}} وتنتهي في {{endDate}} ما لم تُجدد"],
            ["الأجرة المتفق عليها........ (........) (فقط........ (........) لا غير)",
             "الأجرة المتفق عليها {{amountNum}} (فقط {{amountWords}} لا غير)"]
        ],
        "cells": cells(4, 5),
    },
    {
        "id": "residential-lease", "title": "عقد إيجار سكني", "fileBase": "عقد إيجار سكني",
        "source": "files/residential-lease.docx",
        "p1q": ("اسم المؤجر", "صاحب الوحدة، كما في بطاقة الهوية أو العقد."),
        "p2q": ("اسم المستأجر", "الشخص الذي يستأجر الوحدة للسكن."),
        "third": ("وصف الوحدة السكنية", "العنوان والمساحة والملحقات. يظهر في غلاف الملف."),
        "amount": ("إجمالي الأجرة", "إجمالي أجر المدة كاملة بالأرقام. العملة تبقى فراغًا تكتبه أنت."),
        "dur": ("مدة الإيجار بالأشهر", "12"),
        "cover": {"p1": "{{p1}}", "p2": "{{p2}}", "line": "الوحدة السكنية: {{property}} — تاريخ التحرير: {{today}}"},
        "text": [
            [DATE_FIND, DATE_REPL],
            ["مدة الإجارة........ (........) تبدأ من تاريخ........ (........) وتنتهي في........ (........) ما لم تُجدد باتفاق كتابي.",
             "مدة الإجارة {{durWords}} تبدأ من تاريخ {{startDate}} وتنتهي في {{endDate}} ما لم تُجدد باتفاق كتابي."],
            ["الأجرة المتفق عليها........ (........) (فقط........ (........) لا غير)",
             "الأجرة المتفق عليها {{amountNum}} (فقط {{amountWords}} لا غير)"]
        ],
        "cells": cells(4, 5),
    },
    {
        "id": "construction-supervision", "title": "عقد إشراف على التنفيذ", "fileBase": "عقد إشراف على التنفيذ",
        "source": "files/construction-supervision-contract.docx",
        "p1q": ("اسم المالك", "صاحب المشروع، كما في المستندات."),
        "p2q": ("اسم المشرف", "المهندس أو المكتب الذي يشرف على التنفيذ."),
        "third": ("اسم المشروع وموقعه", "يظهر في غلاف الملف."),
        "amount": ("قيمة الأتعاب", "إجمالي الأتعاب بالأرقام فقط. العملة تبقى فراغًا تكتبه أنت."),
        "dur": ("مدة العقد بالأشهر", "6"),
        "cover": {"p1": "{{p1}}", "p2": "{{p2}}", "line": "المشروع: {{project}} — تاريخ التحرير: {{today}}"},
        "text": [
            [DATE_FIND, DATE_REPL],
            ["مدة هذا العقد........ (........) تبدأ من تاريخ........ (........) وتنتهي في........ (........) أو بانتهاء أعمال التنفيذ",
             "مدة هذا العقد {{durWords}} تبدأ من تاريخ {{startDate}} وتنتهي في {{endDate}} أو بانتهاء أعمال التنفيذ"],
            ["الأتعاب المتفق عليها........ (........) (فقط........ (........) لا غير)",
             "الأتعاب المتفق عليها {{amountNum}} (فقط {{amountWords}} لا غير)"]
        ],
        "cells": cells(5, 6),
    },
    {
        "id": "engineering-consultancy", "title": "عقد استشارات هندسية", "fileBase": "عقد استشارات هندسية",
        "source": "files/engineering-consultancy-contract.docx",
        "p1q": ("اسم العميل", "صاحب العمل طالب الاستشارة."),
        "p2q": ("اسم الاستشاري", "المكتب أو المهندس الاستشاري."),
        "third": ("نطاق الاستشارة", "موضوع العمل الاستشاري. يظهر في غلاف الملف."),
        "amount": ("قيمة الأتعاب", "إجمالي الأتعاب بالأرقام فقط. العملة تبقى فراغًا تكتبه أنت."),
        "dur": ("مدة العقد بالأشهر", "3"),
        "cover": {"p1": "{{p1}}", "p2": "{{p2}}", "line": "نطاق الاستشارة: {{project}} — تاريخ التحرير: {{today}}"},
        "text": [
            [DATE_FIND, DATE_REPL],
            ["مدة هذا العقد........ (........) تبدأ من تاريخ....../....../........ وتنتهي في....../....../........، ما لم تُمدد",
             "مدة هذا العقد {{durWords}} تبدأ من تاريخ {{startDate}} وتنتهي في {{endDate}}، ما لم تُمدد"],
            ["الأتعاب المتفق عليها........ (فقط................................ لا غير)",
             "الأتعاب المتفق عليها {{amountNum}} (فقط {{amountWords}} لا غير)"]
        ],
        "cells": cells(5, 6),
    },
    {
        "id": "equipment-rental", "title": "عقد استئجار معدات", "fileBase": "عقد استئجار معدات",
        "source": "files/equipment-rental-contract.docx",
        "p1q": ("اسم المؤجر", "مالك المعدات."),
        "p2q": ("اسم المستأجر", "من يستأجر المعدات."),
        "third": ("وصف المعدات", "نوع المعدات وعددها. يظهر في غلاف الملف."),
        "amount": ("قيمة الأجرة", "بالأرقام فقط. العملة تبقى فراغًا تكتبه أنت."),
        "dur": ("مدة الإيجار بالأشهر", "1"),
        "cover": {"p1": "{{p1}}", "p2": "{{p2}}", "line": "المعدات: {{project}} — تاريخ التحرير: {{today}}"},
        "text": [
            [DATE_FIND, DATE_REPL],
            ["مدة الإيجار........ (........) تبدأ من تاريخ التسليم المثبت في المحضر",
             "مدة الإيجار {{durWords}} تبدأ من تاريخ التسليم المثبت في المحضر"],
            ["الأجرة المتفق عليها........ (........) تُسدد",
             "الأجرة المتفق عليها {{amountNum}} ({{amountWords}}) تُسدد"]
        ],
        "cells": cells(5, 6),
    },
]

TOKENS_JS = """  tokens: function (a, L) {
    var amount = (+a.amount || 0);
    var months = (+a.months || 0);
    return {
      '{{today}}': L.fmtDate(L.todayISO()),
      '{{p1}}': L.convDigits(a.p1 || '.............'),
      '{{p2}}': L.convDigits(a.p2 || '.............'),
      '{{property}}': L.convDigits(a.property || '.............'),
      '{{project}}': L.convDigits(a.project || '.............'),
      '{{city}}': L.convDigits(a.city || '.............'),
      '{{amountNum}}': amount ? L.arDigits(amount) : '.............',
      '{{amountWords}}': amount ? L.numWords(amount) : '.............',
      '{{durNum}}': months ? L.arDigits(months) : '.............',
      '{{durWords}}': months ? L.monthsText(months) : '.............',
      '{{startDate}}': a.start ? L.fmtDate(a.start) : '.............',
      '{{endDate}}': (a.start && months) ? L.fmtDate(L.addMonths(a.start, months)) : '.............'
    };
  }
"""

CONFIG_JS = """/* assets/%(id)s-config.js — أسئلة مولّد «%(title)s» ورموز التعبئة.
   النص القانوني كله في assets/%(id)s-data.js (مولَّد من %(source)s)؛
   هذا الملف لا يحتوي أي بند، بل الأسئلة فقط + كيف تُكتب الإجابة في الفراغ. */
window.CB_CONTRACT = {
  id: '%(id)s',
  questions: [
    { id: 'p1', label: '%(p1label)s', type: 'text', req: true, hint: '%(p1hint)s' },
    { id: 'p2', label: '%(p2label)s', type: 'text', req: true, hint: '%(p2hint)s' },
    { id: 'property', label: '%(thirdlabel)s', type: 'text', req: false, hint: '%(thirdhint)s' },
    { id: 'amount', label: '%(amountlabel)s', type: 'digits', req: true, ph: '50000', hint: '%(amounthint)s' },
    { id: 'months', label: '%(durlabel)s', type: 'digits', req: true, ph: '%(durph)s', val: '%(durph)s',
      hint: 'تاريخ النهاية يُحسب تلقائيًا من تاريخ البداية ومن هذه المدة.' },
    { id: 'start', label: 'تاريخ البداية', type: 'date', req: true,
      hint: 'التاريخ الذي يبدأ منه الالتزام، وهو الأساس في حساب المدة.' },
    { id: 'city', label: 'مدينة تحرير العقد', type: 'text', req: false, ph: 'القاهرة',
      hint: 'تظهر في أول سطر بعد جدول الأطراف. اتركها فارغة إذا لم تُحدَّد بعد.' }
  ],
  names: function (a) { return { p1: a.p1 || '.............', p2: a.p2 || '.............' }; },
  coverLine: function (a, L) { return 'تاريخ التحرير: ' + L.fmtDate(L.todayISO()); },
%(tokens)s};
"""

for c in CONTRACTS:
    json.dump(c, open(os.path.join(OUT, c['id'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    js = CONFIG_JS % {
        'id': c['id'], 'title': c['title'], 'source': c['source'],
        'p1label': c['p1q'][0], 'p1hint': c['p1q'][1],
        'p2label': c['p2q'][0], 'p2hint': c['p2q'][1],
        'thirdlabel': c['third'][0], 'thirdhint': c['third'][1],
        'amountlabel': c['amount'][0], 'amounthint': c['amount'][1],
        'durlabel': c['dur'][0], 'durph': c['dur'][1],
        'tokens': TOKENS_JS,
    }
    root = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
    open(os.path.join(root, 'assets', c['id'] + '-config.js'), 'w', encoding='utf-8').write(js)
    print('config', c['id'])
