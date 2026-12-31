/* واجهة أداة فحص العقد — لا اتصال بأي جهة، ولا تخزين */
(function () {
  'use strict';

  var ta = document.getElementById('contractText');
  var runBtn = document.getElementById('runBtn');
  var clearBtn = document.getElementById('clearBtn');
  var exampleBtn = document.getElementById('exampleBtn');
  var printBtn = document.getElementById('printBtn');
  var report = document.getElementById('report');
  var emptyMsg = document.getElementById('toolEmpty');
  var findingsEl = document.getElementById('findings');
  var chipsEl = document.getElementById('chips');
  var verdictEl = document.getElementById('verdict');
  var verdictLabel = document.getElementById('verdictLabel');
  var verdictText = document.getElementById('verdictText');
  var statsEl = document.getElementById('reportStats');
  var countEl = document.getElementById('charCount');
  var menuBtn = document.getElementById('menuBtn');
  var nav = document.getElementById('nav');

  if (!ta || !runBtn || !report) return;

  var AR = '٠١٢٣٤٥٦٧٨٩';
  function num(n) { return String(n).replace(/[0-9]/g, function (d) { return AR[+d]; }); }

  function updateCount() {
    var v = ta.value.trim();
    var w = v ? v.split(/\s+/).length : 0;
    countEl.textContent = num(w) + ' كلمة';
  }

  /* القائمة على الموبايل */
  if (menuBtn && nav) {
    menuBtn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  var last = null;
  var filter = 'all';

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined && text !== null) n.textContent = text;
    return n;
  }

  function renderStats(res) {
    statsEl.innerHTML = '';
    var rows = [
      ['البنود', res.stats.clauses],
      ['الفقرات', res.stats.paragraphs],
      ['ملاحظات عالية', res.counts.high],
      ['بقية الملاحظات', res.counts.mid + res.counts.low + res.counts.note]
    ];
    rows.forEach(function (r) {
      var d = el('div');
      d.appendChild(el('dt', null, r[0]));
      d.appendChild(el('dd', null, num(r[1])));
      statsEl.appendChild(d);
    });
  }

  function renderChips(res) {
    var defs = [
      ['all', 'الكل', res.findings.length],
      ['3', 'عالٍ', res.counts.high],
      ['2', 'متوسط', res.counts.mid],
      ['1', 'منخفض', res.counts.low],
      ['0', 'ملاحظات', res.counts.note]
    ];
    chipsEl.innerHTML = '';
    defs.forEach(function (d) {
      if (d[0] !== 'all' && d[2] === 0) return;
      var b = el('button', 'chip', d[1]);
      b.type = 'button';
      b.setAttribute('aria-pressed', filter === d[0] ? 'true' : 'false');
      b.appendChild(el('span', 'n', num(d[2])));
      b.addEventListener('click', function () {
        filter = d[0];
        renderChips(res);
        renderFindings(res);
      });
      chipsEl.appendChild(b);
    });
  }

  function renderFindings(res) {
    findingsEl.innerHTML = '';
    var list = res.findings.filter(function (f) { return filter === 'all' || String(f.severity) === filter; });
    if (!list.length) {
      var li = el('li', 'find');
      li.appendChild(el('p', 'find-title', 'لا ملاحظات في هذا المستوى.'));
      findingsEl.appendChild(li);
      return;
    }
    list.forEach(function (f) {
      var li = el('li', 'find');
      var head = el('div', 'find-head');
      head.appendChild(el('span', 'sev sev-' + f.severity, f.sevLabel));
      head.appendChild(el('h3', 'find-title', f.title));
      if (f.ref) head.appendChild(el('span', 'find-ref', f.ref));
      li.appendChild(head);
      if (f.quote) {
        var q = el('blockquote', 'find-quote');
        q.appendChild(document.createTextNode('«' + f.quote + '»'));
        li.appendChild(q);
      }
      var body = el('div', 'find-body');
      var why = el('div', 'why');
      why.appendChild(el('h4', null, 'لماذا هو عيب'));
      why.appendChild(el('p', null, f.why));
      var fix = el('div', 'fix');
      fix.appendChild(el('h4', null, 'كيف يتصلح'));
      fix.appendChild(el('p', null, f.fix));
      body.appendChild(why);
      body.appendChild(fix);
      li.appendChild(body);
      findingsEl.appendChild(li);
    });
  }

  function render(res) {
    last = res;
    verdictEl.setAttribute('data-level', res.verdict.level);
    verdictLabel.textContent = res.verdict.label;
    verdictText.textContent = res.verdict.text;
    renderStats(res);
    filter = 'all';
    renderChips(res);
    renderFindings(res);
    report.hidden = false;
    emptyMsg.hidden = true;
    report.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  function run() {
    var text = ta.value;
    if (!text || !text.trim()) {
      report.hidden = true;
      emptyMsg.hidden = false;
      emptyMsg.textContent = 'لا يوجد نص لفحصه. الصق نص العقد أولًا.';
      ta.focus();
      return;
    }
    var res = window.CheckEngine.analyze(text);
    if (!res.ok && res.reason === 'short') {
      report.hidden = true;
      emptyMsg.hidden = false;
      emptyMsg.textContent = 'النص أقصر من أن يُفحص (' + num(res.words) + ' كلمة). الصق العقد كاملًا أو بندًا كاملًا، بحد أدنى أربعون كلمة.';
      return;
    }
    render(res);
  }

  runBtn.addEventListener('click', run);
  ta.addEventListener('input', updateCount);
  ta.addEventListener('keydown', function (e) {
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') { e.preventDefault(); run(); }
  });

  clearBtn.addEventListener('click', function () {
    ta.value = '';
    updateCount();
    report.hidden = true;
    emptyMsg.hidden = false;
    emptyMsg.textContent = 'لم يُفحص شيء بعد. الصق النص ثم اضغط «افحص العقد».';
    ta.focus();
  });

  if (printBtn) printBtn.addEventListener('click', function () { window.print(); });

  /* مثال توضيحي: عقد خدمات قصير فيه أخطاء متعمّدة */
  var EXAMPLE = [
    'عقد تقديم خدمات برمجية',
    '',
    'الطرف الأول: شركة النخبة للتجارة، ويمثلها المدير العام.',
    'الطرف الثاني: شركة الحلول الرقمية، ويمثلها مديرها التنفيذي.',
    '',
    'اتفق الطرفان على ما يلي:',
    '',
    'البند الأول: موضوع العقد',
    '١-١ يلتزم الطرف الثاني بتطوير موقع إلكتروني للطرف الأول يشمل الصفحات الرئيسية ونظام إدارة المحتوى.',
    '١-٢ يلتزم الطرف الثاني بتنفيذ ما يلزم حسب الاتفاق.',
    '',
    'البند الثاني: المقابل',
    '٢-١ يدفع الطرف الأول للطرف الثاني مقابلًا قدره عشرة آلاف (١٠٠٠٠) بالعملة المتفق عليها، على دفعتين: الأولى عند بدء العمل، والثانية عند التسليم.',
    '',
    'البند الثالث: المدة',
    '٣-١ مدة العقد سنة واحدة تبدأ من تاريخ التوقيع، ويتجدد تلقائيًا ما لم يخطر أحد الطرفين الآخر.',
    '',
    'البند الرابع: التأخير',
    '٤-١ إذا تأخر الطرف الثاني عن موعد التسليم استحق على كل يوم تأخير غرامة ٥٠٠ دون حد أقصى.',
    '',
    'البند الخامس: الإنهاء',
    '٥-١ يجوز لأي من الطرفين إنهاء العقد.',
    '',
    'البند السادس: أحكام عامة',
    '٦-١ يخضع هذا العقد لأحكام القانون، وتختص المحكمة المختصة بالنظر في أي نزاع ينشأ عنه.',
    '٦-٢ تُطبق أحكام البند العاشر في شأن السرية.',
    '٦-٣ يُعد إخطار الطرف الآخر بمدة ثلاثة (٥) أيام إخطارًا صحيحًا.'
  ].join('\n');

  exampleBtn.addEventListener('click', function () {
    ta.value = EXAMPLE;
    updateCount();
    run();
  });

  updateCount();
})();
