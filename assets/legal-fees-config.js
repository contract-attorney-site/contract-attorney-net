/* assets/legal-fees-config.js — أسئلة مولّد «عقد أتعاب محاماة» ورموز التعبئة.
   النص القانوني كله في assets/legal-fees-data.js (مولَّد من files/legal-fees-contract.docx)؛
   هذا الملف لا يحتوي أي بند، بل الأسئلة فقط + كيف تُكتب الإجابة في الفراغ. */
window.CB_CONTRACT = {
  id: 'legal-fees',
  questions: [
    { id: 'p1', label: 'اسم الموكِّل', type: 'text', req: true,
      hint: 'العميل صاحب المصلحة في القضية أو المهمة، كما في التوكيل.' },
    { id: 'p2', label: 'اسم المحامي', type: 'text', req: true,
      hint: 'المحامي أو المكتب الذي يتولى المهمة. يُكتب في صدر العقد وفي التوقيع.' },
    { id: 'project', label: 'وصف القضية أو المهمة', type: 'text', req: true,
      hint: 'يُكتب في البند الثالث: نوع القضية أو الاستشارة والجهة المختصة.' },
    { id: 'amount', label: 'قيمة الأتعاب', type: 'digits', req: true, ph: '20000',
      hint: 'بالأرقام فقط. العملة وطريقة السداد وجدول الدفعات تبقى فراغًا تكتبها أنت.' },
    { id: 'city', label: 'مدينة تحرير العقد', type: 'text', req: false, ph: 'القاهرة',
      hint: 'تظهر في أول سطر بعد جدول الأطراف. اتركها فارغة إذا لم تُحدَّد بعد.' }
  ],
  names: function (a) { return { p1: a.p1 || '.............', p2: a.p2 || '.............' }; },
  coverLine: function (a, L) { return 'تاريخ التحرير: ' + L.fmtDate(L.todayISO()); },
  tokens: function (a, L) {
    var amount = (+a.amount || 0);
    return {
      '{{today}}': L.fmtDate(L.todayISO()),
      '{{p1}}': L.convDigits(a.p1 || '.............'),
      '{{p2}}': L.convDigits(a.p2 || '.............'),
      '{{project}}': L.convDigits(a.project || '.............'),
      '{{city}}': L.convDigits(a.city || '.............'),
      '{{amountNum}}': amount ? L.arDigits(amount) : '.............',
      '{{amountWords}}': amount ? L.numWords(amount) : '.............'
    };
  }
};
