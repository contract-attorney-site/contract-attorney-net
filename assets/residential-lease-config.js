/* assets/residential-lease-config.js — أسئلة مولّد «عقد إيجار سكني» ورموز التعبئة.
   النص القانوني كله في assets/residential-lease-data.js (مولَّد من files/residential-lease.docx)؛
   هذا الملف لا يحتوي أي بند، بل الأسئلة فقط + كيف تُكتب الإجابة في الفراغ. */
window.CB_CONTRACT = {
  id: 'residential-lease',
  questions: [
    { id: 'p1', label: 'اسم المؤجر', type: 'text', req: true, hint: 'صاحب الوحدة، كما في بطاقة الهوية أو العقد.' },
    { id: 'p2', label: 'اسم المستأجر', type: 'text', req: true, hint: 'الشخص الذي يستأجر الوحدة للسكن.' },
    { id: 'property', label: 'وصف الوحدة السكنية', type: 'text', req: false, hint: 'العنوان والمساحة والملحقات. يظهر في غلاف الملف.' },
    { id: 'amount', label: 'إجمالي الأجرة', type: 'digits', req: true, ph: '50000', hint: 'إجمالي أجر المدة كاملة بالأرقام. العملة تبقى فراغًا تكتبه أنت.' },
    { id: 'months', label: 'مدة الإيجار بالأشهر', type: 'digits', req: true, ph: '12', val: '12',
      hint: 'تاريخ النهاية يُحسب تلقائيًا من تاريخ البداية ومن هذه المدة.' },
    { id: 'start', label: 'تاريخ البداية', type: 'date', req: true,
      hint: 'التاريخ الذي يبدأ منه الالتزام، وهو الأساس في حساب المدة.' },
    { id: 'city', label: 'مدينة تحرير العقد', type: 'text', req: false, ph: 'القاهرة',
      hint: 'تظهر في أول سطر بعد جدول الأطراف. اتركها فارغة إذا لم تُحدَّد بعد.' }
  ],
  names: function (a) { return { p1: a.p1 || '.............', p2: a.p2 || '.............' }; },
  coverLine: function (a, L) { return 'تاريخ التحرير: ' + L.fmtDate(L.todayISO()); },
  tokens: function (a, L) {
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
};
