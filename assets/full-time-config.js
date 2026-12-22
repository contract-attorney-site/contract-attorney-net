/* assets/full-time-config.js — أسئلة مولّد «عقد عمل بدوام كامل» ورموز التعبئة.
   النص القانوني كله في assets/full-time-data.js (مولَّد من files/full-time.docx)؛
   هذا الملف لا يحتوي أي بند، بل الأسئلة فقط + كيف تُكتب الإجابة في الفراغ. */
window.CB_CONTRACT = {
  id: 'full-time',
  questions: [
    { id: 'employer', label: 'اسم صاحب العمل', type: 'text', req: true,
      ph: 'شركة / مؤسسة / اسم شخص',
      hint: 'يُكتب في جدول أطراف العقد وفي التوقيع. اكتبه كما هو في السجل التجاري أو البطاقة.' },
    { id: 'worker', label: 'اسم العامل', type: 'text', req: true,
      ph: 'الاسم كما في بطاقة الهوية',
      hint: 'العقد يُنسب إلى هذا الاسم في صدره وفي صفحة التوقيع.' },
    { id: 'job', label: 'المسمى الوظيفي', type: 'text', req: true,
      hint: 'يُكتب في البند الثاني وفي غلاف الملف. كلما كان أدق قلّ الخلاف على المهام.' },
    { id: 'wage', label: 'الأجر الشهري', type: 'digits', req: true, ph: '15000',
      hint: 'بالأرقام فقط. العقد يكتبه رقمًا وبالحروف معًا، والعملة تبقى فراغًا تكتبه أنت.' },
    { id: 'years', label: 'مدة العقد بالسنوات', type: 'digits', req: true, ph: '1', val: '1',
      hint: 'البند الثالث في النموذج يقيس المدة بالسنوات. تاريخ الانتهاء يُحسب تلقائيًا.' },
    { id: 'start', label: 'تاريخ بداية العمل', type: 'date', req: true,
      hint: 'تاريخ المباشرة الفعلي، وهو الأساس في المدة التجريبية وحساب الإجازات.' },
    { id: 'probation', label: 'المدة التجريبية بالأيام', type: 'digits', req: false, ph: '90', val: '90',
      hint: 'البند الثالث يحدد سقفها؛ اتركها كما هي إذا لم يكن هناك اتفاق على غيرها.' },
    { id: 'city', label: 'مدينة تحرير العقد', type: 'text', req: false, ph: 'القاهرة',
      hint: 'تظهر في أول سطر بعد جدول الأطراف. اتركها فارغة إذا لم تُحدَّد بعد.' }
  ],
  names: function (a) {
    return { p1: a.employer || '.............', p2: a.worker || '.............' };
  },
  coverLine: function (a, L) {
    return 'المسمى الوظيفي: ' + (a.job || '.............') + ' — تاريخ التحرير: ' + L.fmtDate(L.todayISO());
  },
  tokens: function (a, L) {
    var wage = (+a.wage || 0);
    var years = (+a.years || 0);
    var prob = (+a.probation || 0);
    return {
      '{{today}}': L.fmtDate(L.todayISO()),
      '{{employer}}': L.convDigits(a.employer || '.............'),
      '{{worker}}': L.convDigits(a.worker || '.............'),
      '{{job}}': L.convDigits(a.job || '.............'),
      '{{city}}': L.convDigits(a.city || '.............'),
      '{{wageNum}}': wage ? L.arDigits(wage) : '.............',
      '{{wageWords}}': wage ? L.numWords(wage) : '.............',
      '{{yearsNum}}': years ? L.arDigits(years) : '.............',
      '{{yearsWords}}': years ? L.numWords(years) : '.............',
      '{{startDate}}': a.start ? L.fmtDate(a.start) : '.............',
      '{{endDate}}': (a.start && years) ? L.fmtDate(L.addMonths(a.start, years * 12)) : '.............',
      '{{probNum}}': prob ? L.arDigits(prob) : '.............',
      '{{probWords}}': prob ? L.numWords(prob) : '.............'
    };
  }
};
