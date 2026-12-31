/*!
 * فاحص العقود — محرك التحليل
 * يعمل داخل المتصفح فقط. لا يرسل شيئًا ولا يخزّن شيئًا.
 * لا يعتمد على أي مكتبة خارجية.
 */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) { module.exports = factory(); }
  else { root.CheckEngine = factory(); }
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  /* ============================ أدوات نصية ============================ */

  var AR = { '٠': '0', '١': '1', '٢': '2', '٣': '3', '٤': '4', '٥': '5', '٦': '6', '٧': '7', '٨': '8', '٩': '9', '۰': '0', '۱': '1', '۲': '2', '۳': '3', '۴': '4', '۵': '5', '۶': '6', '۷': '7', '۸': '8', '۹': '9' };

  function latinDigits(s) {
    return String(s).replace(/[٠-٩۰-۹]/g, function (d) { return AR[d] || d; });
  }

  function stripTashkeel(s) {
    return String(s).replace(/[\u0610-\u061A\u064B-\u0652\u0670\u06D6-\u06ED\u0640]/g, '');
  }

  function norm(s) {
    return stripTashkeel(String(s))
      .replace(/[إأآٱ]/g, 'ا')
      .replace(/ى/g, 'ي')
      .replace(/ؤ/g, 'و')
      .replace(/ئ/g, 'ي')
      .replace(/ة/g, 'ه')
      .replace(/[«»"“”'’]/g, ' ')
      .replace(/[^\u0621-\u064Aa-zA-Z0-9\s]/g, ' ')
      .replace(/\s+/g, ' ')
      .trim();
  }

  /* نسخة موحّدة مع خريطة مواضع: كل حرف في الناتج يعرف مكانه في النص الأصلي */
  function normWithMap(s) {
    var str = String(s), out = [], map = [];
    for (var i = 0; i < str.length; i++) {
      var ch = str.charAt(i), t = ch;
      if (/[\u0610-\u061A\u064B-\u0652\u0670\u06D6-\u06ED\u0640]/.test(ch)) continue;
      if (t === '\u0625' || t === '\u0623' || t === '\u0622' || t === '\u0671') t = '\u0627';
      else if (t === '\u0649') t = '\u064A';
      else if (t === '\u0624') t = '\u0648';
      else if (t === '\u0626') t = '\u064A';
      else if (t === '\u0629') t = '\u0647';
      else if (/[\u00AB\u00BB"\u201C\u201D'\u2019]/.test(t)) t = ' ';
      else if (!/[\u0621-\u064Aa-zA-Z0-9\s]/.test(t)) t = ' ';
      out.push(t); map.push(i);
    }
    var text = [], cmap = [];
    for (var j = 0; j < out.length; j++) {
      if (out[j] === ' ' && text.length && text[text.length - 1] === ' ') continue;
      text.push(out[j]); cmap.push(map[j]);
    }
    while (text.length && text[0] === ' ') { text.shift(); cmap.shift(); }
    while (text.length && text[text.length - 1] === ' ') { text.pop(); cmap.pop(); }
    return { text: text.join(''), map: cmap };
  }

  /* تطبيع خفيف: يحذف التشكيل والتطويل فقط ويحافظ على الهمزات والتاء المربوطة */
  function normLight(s) {
    var str = String(s), out = [];
    for (var i = 0; i < str.length; i++) {
      var ch = str.charAt(i);
      if (/[\u0610-\u061A\u064B-\u0652\u0670\u06D6-\u06ED\u0640]/.test(ch)) continue;
      if (!/[\u0621-\u064Aa-zA-Z0-9\s]/.test(ch)) ch = ' ';
      out.push(ch);
    }
    return out.join('').replace(/\s+/g, ' ').trim();
  }

  function tokens(s) {
    var n = norm(s);
    return n ? n.split(' ').filter(function (t) { return t.length > 1; }) : [];
  }

  function words(s) {
    return String(s).replace(/\s+/g, ' ').trim().split(' ').filter(Boolean).length;
  }

  function clip(s, n) {
    s = String(s).replace(/\s+/g, ' ').trim();
    n = n || 200;
    return s.length > n ? s.slice(0, n - 1).replace(/[\s،,.;؛]+$/, '') + '…' : s;
  }

  /* الأرقام العربية الترتيبية ١..٤٠ */
  var ORD = (function () {
    var units = ['', 'الأول', 'الثاني', 'الثالث', 'الرابع', 'الخامس', 'السادس', 'السابع', 'الثامن', 'التاسع'];
    var tens = { 2: 'العشرون', 3: 'الثلاثون', 4: 'الأربعون', 5: 'الخمسون' };
    var m = {};
    for (var u = 1; u <= 9; u++) m[units[u]] = u;
    for (var t = 2; t <= 5; t++) m[tens[t]] = t * 10;
    for (var i = 1; i <= 9; i++) { m[units[i] + ' عشر'] = 10 + i; }
    for (var tt = 2; tt <= 4; tt++) {
      for (var uu = 1; uu <= 9; uu++) { m[(uu === 1 ? 'الحادي' : units[uu]) + ' و' + tens[tt]] = tt * 10 + uu; }
    }
    m['العاشر'] = 10; m['الحادي عشر'] = 11; m['الثاني عشر'] = 12;
    var out = {};
    Object.keys(m).forEach(function (k) { out[norm(k)] = m[k]; });
    return out;
  })();

  /* الأرقام المفردة بالحروف (للمبالغ والمدد) */
  var CARD = (function () {
    var m = {
      'صفر': 0, 'واحد': 1, 'واحده': 1, 'اثنان': 2, 'اثنين': 2, 'اثنتان': 2, 'اثنتين': 2,
      'ثلاثه': 3, 'ثلاث': 3, 'اربع': 4, 'اربعه': 4, 'خمس': 5, 'خمسه': 5, 'ست': 6, 'سته': 6,
      'سبع': 7, 'سبعه': 7, 'ثمان': 8, 'ثمانيه': 8, 'ثماني': 8, 'تسع': 9, 'تسعه': 9,
      'عشر': 10, 'عشره': 10, 'احد عشر': 11, 'احدي عشر': 11, 'اثنا عشر': 12, 'اثني عشر': 12,
      'عشرون': 20, 'عشرين': 20, 'ثلاثون': 30, 'ثلاثين': 30, 'اربعون': 40, 'اربعين': 40,
      'خمسون': 50, 'خمسين': 50, 'ستون': 60, 'ستين': 60, 'سبعون': 70, 'سبعين': 70,
      'ثمانون': 80, 'ثمانين': 80, 'تسعون': 90, 'تسعين': 90,
      'مئه': 100, 'مائه': 100, 'مئتان': 200, 'مئتين': 200, 'ثلاثمئه': 300, 'اربعمئه': 400,
      'خمسمئه': 500, 'ستمئه': 600, 'سبعمئه': 700, 'ثمانمئه': 800, 'تسعمئه': 900,
      'الف': 1000, 'الفان': 2000, 'الفين': 2000, 'الاف': 1000, 'مليون': 1000000, 'مليونان': 2000000
    };
    var out = {};
    Object.keys(m).forEach(function (k) { out[norm(k)] = m[k]; });
    return out;
  })();

  function parseArabicNumber(str) {
    var parts = norm(str).split(' ').filter(Boolean);
    if (!parts.length) return null;
    /* ضم الأعداد المركبة: «اثني عشر»، «أحد عشر» ... */
    var merged = [];
    for (var q = 0; q < parts.length; q++) {
      var pair = parts[q] + ' ' + (parts[q + 1] || '');
      if (CARD[pair] !== undefined) { merged.push(pair); q++; }
      else merged.push(parts[q]);
    }
    parts = merged;
    var total = 0, current = 0, found = false;
    for (var i = 0; i < parts.length; i++) {
      var p = parts[i];
      if (p === 'و') continue;
      if (CARD[p] === undefined) {
        if (/^[0-9]+$/.test(p)) { current += parseInt(p, 10); found = true; continue; }
        continue;                        /* كلمة ليست رقمًا: تُتجاهل ولا تُفسد القراءة */
      }
      var v = CARD[p];
      found = true;
      if (v === 1000000) { total += (current || 1) * 1000000; current = 0; }
      else if (v === 1000 || v === 1000) { current = (current || 1) * 1000; }
      else if (v === 2000) { current = (current || 1) * 2000; }
      else if (v === 2000000) { total += (current || 1) * 2000000; current = 0; }
      else { current += v; }
    }
    total += current;
    return found ? total : null;
  }

  /* ============================ التقسيم إلى بنود ============================ */

  var RE_HEADING = /^\s*(?:ال)?(بند|ماده)\s*(?:رقم\s*)?[\(（]?\s*([٠-٩0-9]{1,2}|[\u0621-\u064A]+(?:\s+(?:و?ال)?[\u0621-\u064A]+){0,3})\s*[\)）]?\s*[:：\-–◆•]?\s*(.*)$/;
  var RE_SUB = /^\s*([٠-٩0-9]{1,2})\s*[\-–ـ.]\s*([٠-٩0-9]{1,2})(?:\s*[\-–ـ.)]|\s|$)\s*(.*)$/;
  var RE_SINGLE = /^\s*([٠-٩0-9]{1,2})\s*[\-–ـ.)]\s+(.*)$/;

  function clauseNumberFrom(raw) {
    raw = String(raw).trim();
    var d = latinDigits(raw);
    if (/^[0-9]+$/.test(d)) return parseInt(d, 10);
    var key = norm(raw).replace(/^ال/, '');
    if (ORD[key] !== undefined) return ORD[key];
    if (ORD['ال' + key] !== undefined) return ORD['ال' + key];
    return null;
  }

  function parse(text) {
    var lines = String(text).replace(/\r/g, '').split('\n');
    var clauses = [], preamble = [], cur = null, orphan = 0;

    for (var i = 0; i < lines.length; i++) {
      var line = lines[i].replace(/\s+/g, ' ').trim();
      if (!line) continue;

      if (/^الملحق\s*(رقم)?\s*[\(（]?\s*[٠-٩0-9]?\s*[\)）]?\s*[:：]/.test(line)) {
        cur = { num: (clauses.length ? clauses[clauses.length - 1].num : 0) + 0.5, heading: 'ملحق', paragraphs: [], plain: [], annex: true };
        clauses.push(cur);
        cur.paragraphs.push({ clause: cur.num, sub: 0, text: line });
        continue;
      }

      var h = line.match(RE_HEADING);
      if (h && clauseNumberFrom(h[2]) !== null && (h[3] || '').length < 160) {
        cur = { num: clauseNumberFrom(h[2]), heading: (h[3] || '').trim(), paragraphs: [], plain: [] };
        clauses.push(cur);
        continue;
      }

      var s = line.match(RE_SUB);
      if (s && cur) {
        cur.paragraphs.push({ clause: parseInt(latinDigits(s[1]), 10), sub: parseInt(latinDigits(s[2]), 10), text: (s[3] || '').trim() });
        continue;
      }

      var one = line.match(RE_SINGLE);
      if (one && !cur) {
        cur = { num: parseInt(latinDigits(one[1]), 10), heading: '', paragraphs: [], plain: [] };
        clauses.push(cur);
        cur.paragraphs.push({ clause: cur.num, sub: 0, text: (one[2] || '').trim() });
        continue;
      }
      if (one && cur) {
        cur.paragraphs.push({ clause: cur.num, sub: 0, text: (one[2] || '').trim() });
        continue;
      }

      if (cur) { cur.plain.push(line); orphan++; }
      else preamble.push(line);
    }

    /* دمج الأسطر غير المرقمة مع آخر فقرة في البند */
    clauses.forEach(function (c) {
      if (c.plain.length) {
        if (c.paragraphs.length) {
          var last = c.paragraphs[c.paragraphs.length - 1];
          last.text = (last.text + ' ' + c.plain.join(' ')).trim();
        } else {
          c.paragraphs.push({ clause: c.num, sub: 0, text: c.plain.join(' ') });
        }
        c.plain = [];
      }
    });

    return { clauses: clauses, preamble: preamble.join('\n') };
  }

  /* ============================ أدوات إخراج ============================ */

  var SEV = { 3: 'عالٍ', 2: 'متوسط', 1: 'منخفض', 0: 'ملاحظة' };

  function mk(id, severity, title, ref, quote, why, fix) {
    return { id: id, severity: severity, sevLabel: SEV[severity], title: title, ref: ref || '', quote: quote || '', why: why || '', fix: fix || '' };
  }

  function sentenceAround(text, index, len) {
    var t = String(text);
    /* نقاط الفراغ (....) ليست نهاية جملة */
    var scan = t.replace(/\.{2,}/g, function (m) { return new Array(m.length + 1).join('\u00B7'); });
    var start = index, end = index + (len || 0);
    var stops = /[.؛!؟\n]/;
    var guard = 0;
    while (start > 0 && !stops.test(scan.charAt(start - 1)) && guard++ < 600) start--;
    guard = 0;
    while (end < scan.length && !stops.test(scan.charAt(end)) && guard++ < 600) end++;
    return clip(t.slice(start, Math.min(end + 1, t.length)), 240);
  }

  function findAll(re, text) {
    var out = [], m;
    re.lastIndex = 0;
    while ((m = re.exec(text)) !== null) {
      out.push({ m: m, index: m.index });
      if (m.index === re.lastIndex) re.lastIndex++;
    }
    return out;
  }

  function refOf(p) {
    if (!p) return '';
    return p.sub ? ('البند ' + toArabicNum(p.clause) + '-' + toArabicNum(p.sub)) : ('البند ' + toArabicNum(p.clause));
  }

  function toArabicNum(n) {
    return String(n).replace(/[0-9]/g, function (d) { return '٠١٢٣٤٥٦٧٨٩'[+d]; });
  }

  /* ============================ الفحوص ============================ */

  function analyze(input) {
    var raw = String(input || '');
    var earlyWords = words(raw);
    if (earlyWords < 40) return { ok: false, reason: 'short', words: earlyWords };
    if (raw.length > 160000) raw = raw.slice(0, 160000);
    var findings = [];
    var text = raw;
    var nm = normWithMap(raw);
    var ntext = nm.text;                /* نسخة موحّدة للمطابقة مع خريطة مواضع */
    function rawIndex(i) { return nm.map[i] === undefined ? raw.length : nm.map[i]; }
    function ctxOf(re, width) { var i = ntext.search(re); return i < 0 ? '' : sentenceAround(raw, rawIndex(i), width || 30); }
    var model = parse(raw);
    var paras = [];
    var annexes = [];
    model.clauses.forEach(function (c) {
      if (c.annex) { annexes.push(c); return; }
      c.paragraphs.forEach(function (p) { paras.push({ clause: c.num, sub: p.sub, heading: c.heading, text: p.text }); });
    });
    var clauseNums = {};
    model.clauses.forEach(function (c) { if (!c.annex) clauseNums[c.num] = c; });
    var subKeys = {};
    paras.forEach(function (p) { if (p.sub) subKeys[p.clause + '-' + p.sub] = p; });

    var blanks = (raw.match(/\.{4,}|…{2,}|_{4,}/g) || []).length;
    var totalWords = words(raw);
    var nlight = normLight(raw);
    var has = function (re) { return re.test(ntext) || re.test(nlight); };

    /* نص نموذج غير مملوء: الفراغات فيه خانات تُملأ، لا عيوب صياغة */
    var filledName = /(?:الاسم الكامل|اسم الطرف|اسم الشركة)[^\n:：]{0,40}[:：]\s*([^\s.][^\n]{2,60})/.test(raw);
    var isTemplate = blanks >= 12 && !filledName;
    var BLANK_DRIVEN = { 'parties.names_blank': 1, 'amount.currency_blank': 1, 'term.blank': 1, 'law.blank': 1, 'court.unspecified': 1 };
    function push(f) {
      if (isTemplate && BLANK_DRIVEN[f.id] && f.severity > 1) {
        f.severity = 1; f.sevLabel = SEV[1];
        f.why = 'خانة تُملأ قبل التوقيع. ' + f.why;
      }
      findings.push(f);
      return f;
    }

    /* ---------- ١) الأطراف ---------- */
    var partyWords = has(/الطرف الاول|الطرف الثاني|الطرفان|طرف اول|طرف ثاني/);
    if (!partyWords) {
      push(mk('parties.missing', 3, 'لا يوجد تعريف بأطراف العقد',
        '', clip(raw, 160),
        'لم نجد في النص ما يسمّي طرفي العقد («الطرف الأول/الطرف الثاني» أو «بين كل من»). العقد بلا أطراف محدَّدين لا يصلح للتنفيذ ولا للإثبات.',
        'اكتب في صدر العقد: اسم كل طرف كاملًا كما في الهوية أو السجل التجاري، وصفته، ثم أشر إليهما بعد ذلك بـ«الطرف الأول» و«الطرف الثاني».'));
    } else {
      var hasNameField = has(/الاسم الكامل|اسم الطرف|اسم الشركه|اسم المؤسسه/);
      var nameFilled = /(?:الاسم الكامل|اسم الطرف|اسم الشركة)[^\n:：]{0,40}[:：]\s*([^\s.][^\n]{2,60})/.test(raw)
        || /(الطرف الأول|الطرف الثاني)\s*(\([^)]{2,30}\))?\s*[:：]\s*([^\s.][^\n]{2,60})/.test(raw)
        || /بين كل من[\s\S]{0,120}[:：]/.test(raw);
      if (!hasNameField && !nameFilled) {
        push(mk('parties.names_blank', 3, 'الطرفان مذكوران بلا أسماء',
          '', clip(raw, 160),
          'النص يستعمل «الطرف الأول» و«الطرف الثاني» دون أن يذكر اسم أي منهما في مكان واضح.',
          'أضف جدول بيانات الأطراف في أول العقد: الاسم الكامل أو اسم الشركة، ورقم الهوية أو السجل التجاري، والصفة.'));
      } else if (!nameFilled) {
        push(mk('parties.names_blank', 2, 'خانات أسماء الأطراف فارغة',
          '', 'خانات الاسم في صدر العقد',
          'وجدنا حقول الأسماء لكنها لم تُملأ. الفراغ في اسم الطرف يجعل تحديد الملتزم موضع نزاع.',
          'املأ اسم كل طرف قبل التوقيع، ولا تترك أي خانة اسم فارغة.'));
      }
      if (!has(/العنوان|محل اقامه|الموطن/) && !/العنوان\s*[:：]?\s*\S/.test(raw)) {
        push(mk('parties.address_missing', 2, 'لا عنوان لأي من الطرفين',
          '', '',
          'العنوان هو محل الإخطارات الرسمية. غيابه يعني أن الإنذار قد لا يُعد مبلَّغًا.',
          'أضف عنوان كل طرف في صدر العقد، واجعله محلًا مختارًا للإخطارات في بند الإخطارات.'));
      }
      if (!has(/رقم الهويه|السجل التجاري|رقم البطاقه|الرقم القومي|السجل المدني/)) {
        push(mk('parties.id_missing', 1, 'لا رقم هوية أو سجل تجاري',
          '', '',
          'رقم الهوية أو السجل التجاري يمنع الخلط بين أشخاص متشابهي الأسماء، ويسهّل التنفيذ.',
          'أضف رقم الهوية للفرد أو رقم السجل التجاري للشركة لكل طرف.'));
      }
    }

    /* ---------- ٢) التاريخ والتوقيع ---------- */
    if (!has(/تاريخ التحرير|حُرر هذا|حرر هذا|بتاريخ|تاريخ التوقيع|تاريخ ابرام|تاريخ الانعقاد/)) {
      push(mk('date.missing', 3, 'لا تاريخ لتحرير العقد',
        '', '',
        'لم نجد تاريخًا لتحرير العقد أو توقيعه. التاريخ يحدد بدء المدد والالتزامات، وغيابه يفتح بابًا لتحديد بدء العقد لاحقًا بغير ما تريد.',
        'اكتب تاريخ التحرير أسفل العنوان وبصيغة كاملة (يوم/شهر/سنة)، وأضف تاريخ التوقيع بجانب كل توقيع.'));
    }
    var tail = raw.slice(Math.max(0, raw.length - Math.max(700, Math.round(raw.length * 0.3))));
    var hasSignatureBlock = /التوقيع\s*[:：]|التوقيع والتاريخ|توقيع الطرف الأول|توقيع الطرف الثاني|الشهود|جدول التوقيعات|الاسم\s*[:：][^\n]{0,80}التاريخ/.test(tail);
    if (!hasSignatureBlock) {
      push(mk('signature.missing', 3, 'لا خانة توقيع',
        '', '',
        'لم نجد في آخر النص جدول توقيعات. العقد الذي لا يُوقَّع يبقى مسودة، وقد يُنازع في قيامه.',
        'أضف في آخر العقد جدولًا: الطرف الأول (الاسم، التوقيع، التاريخ)، الطرف الثاني بالثلاثة نفسها، ثم الشهود إن لزم.'));
    } else if (!has(/الشهود|شاهد اول|شاهد ثاني/)) {
      push(mk('witnesses.missing', 0, 'لا خانة للشهود',
        '', '',
        'وجود الشهود ليس شرطًا لصحة العقد، لكنه يقوّي الإثبات في العقود التي يُخشى إنكارها.',
        'أضف خانتين للشهود إن كان العقد يُبرم خارج جهة رسمية.'));
    }

    /* ---------- ٣) الالتزامات المبهمة ---------- */
    /* نلتقط الصياغة المفتوحة حين تكون هي الالتزام نفسه، لا حين تُوصف بها وسيلة محددة */
    var vague = [
      { re: /(?:يدفع|يسدد|ينفذ|يقدم|يلتزم ب|يقوم ب)\s+(?:كل\s+)?ما يلزم(?!\s+من)/g, label: 'ما يلزم' },
      { re: /الالتزامات اللازمة|بالقدر اللازم دون بيان/g, label: 'اللازم' },
      { re: /حسب الاتفاق(?!\s+(?:المكتوب|الموقّع|المبين|في الملحق))|وفق الاتفاق(?!\s+(?:المكتوب|الموقّع|المبين|في الملحق))/g, label: 'حسب الاتفاق' },
      { re: /كما هو متعارف|وفق العرف|حسب المتعارف عليه/g, label: 'حسب المتعارف' },
      { re: /في حدود المعقول|بما هو معقول/g, label: 'في حدود المعقول' },
      { re: /وما شابه ذلك|أو ما شابه|وما في حكم ذلك/g, label: 'وما شابه' },
      { re: /مبلغ مناسب|مقابل مناسب|تعويض مناسب|أجر مناسب/g, label: 'مبلغ مناسب' }
    ];
    var vagueHits = [];
    vague.forEach(function (v) {
      findAll(v.re, raw).forEach(function (hit) {
        var sent = sentenceAround(raw, hit.index, hit.m[0].length);
        var clarified = /الملحق|الموضح في|المبين في|المكتوب في|المحدد في|المرفق/.test(sent);
        if (!clarified) vagueHits.push({ label: v.label, sent: sent });
      });
    });
    var seenLabel = {};
    vagueHits.filter(function (h) { if (seenLabel[h.label]) return false; seenLabel[h.label] = 1; return true; })
      .slice(0, 2).forEach(function (h, i) {
      push(mk('vague.terms.' + i, 2, 'التزام مبهم: «' + h.label + '»',
        '', h.sent,
        'الصياغة المفتوحة تُفسَّر بعد النزاع على غير ما تريد. الالتزام يجب أن يُقاس بشيء قابل للإثبات: مبلغ، مدة، عدد، أو مستند موقّع.',
        'استبدلها بتحديد مكتوب: ما المطلوب بالضبط، ومتى، وبأي معيار يُعد منفَّذًا. وإن كان التحديد في ملحق، فصرّح باسمه ورقمه.'));
    });

    /* ---------- ٤) الشرط الجزائي / الغرامة ---------- */
    var penaltyIdx = [];
    findAll(/غرامه|شرط جزائي|تعويض اتفاقي|التعويض المتفق عليه|جزاء مالي/g, ntext).forEach(function (h) {
      penaltyIdx.push(h);
    });
    if (penaltyIdx.length) {
      var penSent = penaltyIdx.map(function (h) { return sentenceAround(raw, rawIndex(h.index), h.m[0].length); });
      var penAll = penSent.join(' ');
      var capRe = /بحد اقصي|حد اقصي|سقف|لا تتجاوز|لا يزيد علي|بما لا يجاوز/;
      var capNegated = /(دون|بلا|بدون)\s+(حد اقصي|سقف)|دون حد اقصي/.test(norm(penAll));
      if (capNegated) {
        push(mk('penalty.no_cap', 3, 'غرامة بلا سقف — والنص ينص على ذلك صراحة',
          '', clip(penSent[0], 240),
          'البند يذكر الغرامة ثم ينفي وجود سقف لها. الغرامة بلا سقف قد تتجاوز قيمة العقد كله، ويُرجَّح ألا يُعتمد ما يجاوز الضرر الفعلي.',
          'احذف نفي السقف، وأضف حدًّا أعلى: نسبة من قيمة العقد أو مبلغًا محددًا.'));
      } else if (!capRe.test(norm(penAll))) {
        push(mk('penalty.no_cap', 3, 'غرامة أو شرط جزائي بلا سقف',
          '', clip(penSent[0], 240),
          'الغرامة بلا سقف يمكن أن تتجاوز قيمة العقد نفسه، وقد يرفض القاضي ما يجاوز الضرر الفعلي. السقف يحمي الطرفين معًا.',
          'أضف حدًّا أعلى صريحًا: «بحد أقصى ...% من قيمة العقد» أو مبلغ محدد، واربطه بالضرر الفعلي.'));
      } else {
        var capBlank = penSent.some(function (s) { return /(بحد اقصي|حد اقصي|سقف|لا تتجاوز)[^.]{0,40}(\.{4,}|…|ـ{3,})/.test(norm(s)); });
        if (capBlank) {
          push(mk('penalty.cap_blank', 3, 'سقف الغرامة تُرك فارغًا',
            '', clip(penSent.filter(function (s) { return /(بحد اقصي|سقف|لا تتجاوز)/.test(norm(s)); })[0], 240),
            'البند يذكر سقفًا لكنه لم يُحدد. الفراغ يُقرأ لاحقًا لصالح من يتمسك بأعلى تقدير.',
            'اكتب السقف قبل التوقيع: نسبة من قيمة العقد أو مبلغًا محددًا.'));
        }
      }
      if (!/(عن|علي|على|لكل)\s+كل\s+يوم|يوم\s+(تاخير|تاخر)|لكل يوم|نسبه .* عن كل يوم/.test(norm(penAll)) && /تاخير|تاخر/.test(norm(penAll))) {
        push(mk('penalty.no_basis', 2, 'غرامة التأخير بلا أساس حساب',
          '', clip(penSent[0], 220),
          'ذكر الغرامة دون أساس واضح للحساب (لكل يوم، لكل أسبوع، لكل إخلال) يجعل مقدارها موضع خلاف.',
          'حدد الأساس: مقدار الغرامة عن كل يوم تأخير، ومن أي تاريخ يبدأ الاحتساب.'));
      }
    }

    /* ---------- ٥) القانون الحاكم والمحكمة والتحكيم ---------- */
    var lawRe = /القانون الواجب التطبيق|القانون الحاكم|يخضع .{0,40}لاحكام|تخضع .{0,40}لاحكام|القانون المعمول به/;
    var disputeRe = /تسويه|تسوية|النزاع|المنازعات|المحكمه المختصه|المحاكم المختصه|التحكيم/;
    var hasLaw = has(lawRe), hasDispute = has(disputeRe);
    if (!hasLaw) {
      push(mk('law.missing', 3, 'لا بند للقانون الواجب التطبيق',
        '', '',
        'العقد لا يحدد القانون الذي يُفسَّر به. عند النزاع يبقى الاختيار للمحكمة، وقد يطبق قانونًا لا تتوقعه.',
        'أضف بندًا صريحًا: «يخضع هذا العقد وتفسيره لأحكام قانون دولة .........».'));
    } else if (!/دوله\s*[^\s.]{3,}|في الدوله|مصر|السعوديه|السعودية|الامارات|الإمارات|الكويت|قطر|البحرين|عمان|الاردن|الأردن|المغرب|تونس|الجزائر|ليبيا|العراق|السودان|لبنان|سوريا|فلسطين|اليمن/.test(normLight((paras.filter(function (p) { return /القانون الواجب التطبيق|القانون الحاكم|يخضع .{0,40}لاحكام|تخضع .{0,40}لاحكام/.test(norm(p.text) + ' ' + normLight(p.text)); })[0] || {}).text || ''))) {
      push(mk('law.blank', 2, 'القانون الواجب التطبيق غير محدد بدولة',
        '', clip((paras.filter(function (p) { return /يخضع|تخضع/.test(norm(p.text)) && /احكام/.test(norm(p.text)); })[0] || {}).text || '', 220),
        'البند يقول إن العقد يخضع لأحكام القانون، دون تسمية قانون دولة بعينه. هذا ليس اختيارًا لقانون، بل إحالة مفتوحة يحددها القاضي.',
        'اكتب الدولة صريحة: «يخضع هذا العقد لأحكام قانون دولة .........».'));
    } else if (/(دوله|بلد)\s*(\.{4,}|…|ـ{3,})|في الدوله\b(?!\.)/.test(raw) && !/دوله\s+[^\s.]{3,}/.test(latinDigits(raw))) {
      push(mk('law.blank', 2, 'دولة القانون الواجب التطبيق غير مكتوبة',
        '', clip(ctxOf(/(دوله|بلد)\s*(\.{4,}|…|ـ{3,})|في الدوله(\s|$)/, 40), 220),
        'البند يحيل إلى «الدولة» أو يتركها نقاطًا. إن كانت الدولة غير محددة، فالبند لا يختار قانونًا في الحقيقة.',
        'اكتب اسم الدولة صريحًا في بند القانون الواجب التطبيق، أو عرّف «الدولة» في بنود التعريفات.'));
    }
    if (!hasDispute) {
      push(mk('disputes.missing', 3, 'لا بند لتسوية المنازعات',
        '', '',
        'لا يوجد في النص ما يحدد كيف يُحسم النزاع: محكمة، اختصاص، أو تحكيم. غياب ذلك يعني نزاعًا أوليًا على الجهة التي تنظر الخلاف.',
        'أضف بندًا واحدًا: تسوية ودية بمدة محددة، ثم المحكمة المختصة (أو التحكيم) مع تحديد المكان.'));
    } else {
      var courtRe = /المحكمه المختصه|المحاكم المختصه|محاكم|المحكمه/;
      if (has(courtRe) && !/(محكمه|محاكم)\s+[^\s.]{2,}|المحكمه المختصه في|محاكم دوله|محاكم ال|مكانيا ونوعيا|نوعيا ومكانيا/.test(norm(raw))) {
        push(mk('court.unspecified', 2, 'المحكمة المختصة غير محددة',
          '', clip(ctxOf(/المحكمه المختصه|المحاكم المختصه/, 30), 220),
          'الإحالة إلى «المحكمة المختصة» دون تحديد الدولة أو المدينة تترك الاختصاص لقواعد عامة قد تنقل النزاع إلى مكان بعيد عنك.',
          'حدد المحكمة أو المدينة: «تختص محاكم ......... بالنظر في أي نزاع».'));
      }
      if (has(/(^|\s)(التحكيم|هيئه تحكيم|محكمين|محكم واحد)(\s|$)/)) {
        var arbCtx = ctxOf(/(^|\s)(التحكيم|هيئه تحكيم)(\s|$)/, 40);
        var arbFull = norm(arbCtx);
        var arbGaps = [];
        if (!/(مركز|هيئه|غرفه|مؤسسه) تحكيم|قواعد التحكيم/.test(norm(raw))) arbGaps.push('جهة التحكيم');
        if (!/مقر التحكيم|مكان التحكيم|ينعقد التحكيم في/.test(norm(raw))) arbGaps.push('مقر التحكيم');
        if (!/محكم واحد|ثلاثه محكمين|عدد المحكمين/.test(norm(raw))) arbGaps.push('عدد المحكمين');
        if (arbGaps.length) {
          push(mk('arbitration.incomplete', 3, 'بند تحكيم ناقص: ' + arbGaps.join('، '),
            '', clip(arbCtx, 240),
            'بند التحكيم الذي لا يحدد الجهة والمقر وعدد المحكمين يتحول إلى نزاع على صحة البند نفسه قبل النظر في الموضوع.',
            'إما استكمل بند التحكيم (الجهة، المقر، عدد المحكمين، اللغة)، أو استبدله بشرط اختصاص المحكمة. لا تترك الاثنين معًا.'));
        }
        if (has(courtRe) && !/التحكيم او|او التحكيم|بدل|عوضا/.test(norm(raw))) {
          push(mk('arbitration.and_courts', 2, 'التحكيم والمحكمة مذكوران معًا',
            '', clip(arbCtx, 220),
            'وجود التحكيم واختصاص المحكمة في العقد نفسه يخلق تعارضًا في تحديد الجهة التي تنظر النزاع.',
            'اختر طريقًا واحدًا: تحكيم كامل الشروط، أو محكمة محددة. وإن أردت البديل، فاكتبه صريحًا («أو ... إن تعذر»).'));
        }
      }
    }

    /* ---------- ٦) المدة ---------- */
    var termPara = paras.filter(function (p) { return /مده (هذا العقد|العقد|الاجاره|الاتفاقيه|التعاقد|هذه الاتفاقيه)|مدة العقد|مده الاتفاقيه/.test(norm(p.text)); })[0];
    var termCtx = termPara ? termPara.text : null;
    var termIdx = termPara ? 1 : -1;
    var hasTerm = termIdx >= 0 || has(/مده هذا العقد|مدة العقد/);
    if (hasTerm) {
      var tctx = norm(termCtx || '');
      var termInAnnex = /الملحق/.test(tctx);
      var sevStart = termInAnnex ? 1 : 3, sevEnd = termInAnnex ? 1 : 3;
      var hasStart = /تبدا من|يبدا من|تاريخ التوقيع|تاريخ بدء|من تاريخ|تاريخ توقيعها/.test(tctx);
      var hasEnd = /تنتهي|ينتهي|لمده .*(شهر|سنه|يوم)|مده .*(شهر|سنه)/.test(tctx);
      if (!hasStart) {
        push(mk('term.no_start', sevStart, termInAnnex ? 'المدة محالة إلى الملحق بلا تاريخ بداية في المتن' : 'مدة العقد بلا تاريخ بداية',
          '', clip(termCtx || '', 240),
          'البند يذكر المدة لكنه لا يحدد من أين تبدأ. بداية غير محددة تعني أن كل مدة في العقد (تجربة، إخطار، سداد) بلا نقطة ارتكاز.',
          'اكتب: «مدة العقد ... تبدأ من تاريخ ......... وتنتهي في .........».'));
      }
      if (!hasEnd) {
        push(mk('term.no_end', sevEnd, termInAnnex ? 'المدة محالة إلى الملحق بلا نهاية في المتن' : 'مدة العقد بلا تاريخ نهاية',
          '', clip(termCtx || '', 240),
          'لم نجد في بند المدة ما يحدد نهايتها. العقد بلا نهاية واضحة قد يُقرأ عقدًا غير محدد المدة بأحكام لا تريدها.',
          'حدد النهاية: تاريخ صريح، أو مدة محسوبة من البداية، مع قاعدة واضحة للتجديد.'));
      }
      if (/(\.{4,}|…|ـ{3,})/.test(termCtx || '') && !/[٠-٩0-9]/.test(termCtx || '')) {
        push(mk('term.blank', 2, 'مدة العقد تُركت فارغة',
          '', clip(termCtx || '', 240),
          'بند المدة فيه فراغ لم يُملأ. الفراغ في المدة يجعل العقد قابلًا للقراءة بأي مدة.',
          'املأ المدة وتاريخي البداية والنهاية قبل التوقيع.'));
      }
    }

    /* ---------- ٧) الإنهاء والإخطار ---------- */
    var hasTermination = has(/انهاء العقد|فسخ العقد|الانهاء|الفسخ|ينتهي العقد/);
    if (!hasTermination) {
      push(mk('termination.missing', 2, 'لا بند لإنهاء العقد',
        '', '',
        'لا يوجد نص يحدد كيف ينتهي العقد قبل مدته، ولا ما يترتب على الإنهاء. غيابه يترك الطرفين في تقدير القاضي.',
        'أضف بندًا: حالات الإنهاء، مدة الإخطار، فترة المعالجة، وتسوية ما استحق حتى تاريخ الإنهاء.'));
    } else {
      var termParas = paras.filter(function (p) { return /انهاء|فسخ|ينتهي العقد/.test(norm(p.text)); });
      var noticeRe = /(اخطار|اشعار)[^.]{0,60}(قبل|خلال|مده)?[^.]{0,30}(يوم|شهر|اسبوع)|(قبل)[^.]{0,20}(يوم|شهر)[^.]{0,20}(اخطار|اشعار)/;
      var anyNotice = termParas.some(function (p) { return noticeRe.test(norm(p.text)); });
      if (!anyNotice) {
        push(mk('termination.no_notice', 3, 'إنهاء بلا مدة إخطار',
          termParas[0] ? refOf(termParas[0]) : '', clip((termParas[0] || {}).text || '', 240),
          'بند الإنهاء لا يذكر مدة إخطار. الإنهاء بلا مدة يفتح النزاع على ما استحق وما فات، وعلى تعويض الإنهاء المفاجئ.',
          'اكتب مدة الإخطار صريحة: «بإخطار كتابي قبل ... يومًا»، ومدة معالجة الإخلال إن كان الإنهاء لسبب.'));
      }
      if (termParas.some(function (p) { return /(دون اخطار|بدون اخطار|دون اشعار|بدون اشعار)/.test(norm(p.text)); }) &&
          termParas.some(function (p) { return noticeRe.test(norm(p.text)); })) {
        var imm = termParas.filter(function (p) { return /(دون اخطار|بدون اخطار|دون اشعار|بدون اشعار)/.test(norm(p.text)); })[0];
        push(mk('termination.immediate', 1, 'إنهاء دون إخطار بجانب إنهاء بمدة إخطار',
          refOf(imm), clip(imm.text, 220),
          'العقد يجيز الإنهاء الفوري في موضع، ويشترط إخطارًا في موضع آخر. الصياغة تحتاج ترتيبًا: حالات الفورية، وحالات الإخطار.',
          'افصل الحالات: الإنهاء الفوري لأسباب محددة (إخلال جسيم غير قابل للمعالجة)، والإنهاء بمدة إخطار لغيرها.'));
      }
    }
    if (!has(/الاخطارات|الاشعارات|تبادل المراسلات|عناوين الطرفين|محل مختار|محل الاخطار|بيانات التواصل|يعد الاخطار/)) {
      push(mk('notice.block_missing', 1, 'لا بند للإخطارات',
        '', '',
        'لا يوجد بند يحدد عنوان الإخطار ووسيلته ومتى يُعد مبلَّغًا. غيابه يعني أن كل إخطار قابل للإنكار.',
        'أضف بندًا: عناوين الطرفين وبريدهما الإلكتروني، والوسائل المقبولة، وقاعدة الإبلاغ (تاريخ الإرسال أو التسليم).'));
    }

    /* ---------- ٨) التكرار والتعارض ---------- */
    var paraTokens = paras.map(function (p) { return { p: p, set: tokens(p.text), w: words(p.text) }; });
    var dupPairs = [];
    var windowSize = paraTokens.length > 300 ? 40 : paraTokens.length;
    for (var a = 0; a < paraTokens.length; a++) {
      for (var b = a + 1; b < Math.min(paraTokens.length, a + windowSize); b++) {
        var A = paraTokens[a], B = paraTokens[b];
        if (A.w < 16 || B.w < 16) continue;
        if (Math.min(A.w, B.w) / Math.max(A.w, B.w) < 0.6) continue;
        var small = A.set.length <= B.set.length ? A.set : B.set;
        var big = A.set.length <= B.set.length ? B.set : A.set;
        var bigSet = {}; big.forEach(function (t) { bigSet[t] = 1; });
        var inter = small.filter(function (t) { return bigSet[t]; }).length;
        var contain = inter / Math.max(1, small.length);
        if (contain >= 0.78) dupPairs.push({ a: A.p, b: B.p, score: contain });
      }
    }
    dupPairs.sort(function (x, y) { return y.score - x.score; });
    var dupShown = {}, dupCount = 0;
    dupPairs.forEach(function (d) {
      var key = Math.min(d.a.clause, d.b.clause) + '-' + Math.max(d.a.clause, d.b.clause);
      if (dupShown[key] || dupCount >= 2) return;
      dupShown[key] = 1; dupCount++;
      push(mk('duplicate.paragraph.' + dupCount, 2, 'نص مكرر في موضعين',
        refOf(d.a) + ' و' + refOf(d.b), clip(d.b.text, 220),
        'البندان يقولان الشيء نفسه تقريبًا. التكرار يفتح باب التعارض عند التعديل: تُعدّل واحدًا ويبقى الآخر.',
        'احتفظ ببند واحد في موضعه المناسب، واحذف الآخر أو أحل إليه صريحًا.'));
    });

    /* موضوعات البنود: لرصد تكرار الموضوع ولرصد البند في غير موضعه */
    var TOPICS = [
      { id: 'assignment', label: 'التنازل والتأجير من الباطن',
        strong: /لا يجوز لاي طرف (ان ينقل هذا العقد|التنازل عن العقد)|نقل هذا العقد|التنازل عن العقد|تاجير العين من الباطن|التعاقد من الباطن|التنازل عن الاجاره/,
        weak: /تنازل|تاجير من الباطن|نقل العقد|تمكين الغير/ },
      { id: 'amendment', label: 'تعديل العقد',
        strong: /لا يعدل (هذا العقد|هذه الاتفاقيه)|لا يعد هذا العقد|يستكمل هذا العقد|لا يستكمل|تعديل شفهي|تعديلات شفهيه/,
        weak: /تعديل|يستكمل|ملحق موقّع/ },
      { id: 'invalidity', label: 'البطلان الجزئي',
        strong: /اذا بطل بند|بطل بند من بنود|تعذر تنفيذه|البطلان الجزئي|بطلان بند/,
        weak: /بطلان|باطل|بقي ما عداه/ },
      { id: 'inspection', label: 'الزيارة والفحص', strong: /الزياره والفحص|حق الفحص|الدخول الي العين/, weak: /زياره|فحص|دخول|معاينه/ },
      { id: 'notices', label: 'الإخطارات', strong: /الاخطارات|يعد الاخطار مبلغ|موطن مختار/, weak: /اخطار|مراسلات|عناوين/ },
      { id: 'force', label: 'القوة القاهرة', strong: /القوه القاهره/, weak: /قوه قاهره|القوه القاهره/ },
      { id: 'confid', label: 'السرية', strong: /المعلومات السريه|التزام السريه/, weak: /سريه/ },
      { id: 'dispute', label: 'القانون والمنازعات', strong: /القانون الواجب التطبيق|المحكمه المختصه|تسويه النزاع|التحكيم/, weak: /نزاع|محكمه|قانون/ },
      { id: 'payment', label: 'السداد', strong: /طريقه السداد|الاجره وطريقه|المقابل المالي/, weak: /سداد|دفع|فاتوره|اجره/ },
      { id: 'term', label: 'المدة', strong: /مده العقد|مده هذه الاتفاقيه|مده الاجاره/, weak: /مده|تبدا من|تنتهي في/ },
      { id: 'penalty', label: 'الغرامة', strong: /غرامه تاخير|شرط جزائي/, weak: /غرامه|جزاء/ },
      { id: 'ip', label: 'الملكية الفكرية', strong: /الملكيه الفكريه|حقوق الملكيه الفكريه/, weak: /ترخيص|حقوق الملكيه/ },
      { id: 'termination', label: 'الإنهاء', strong: /الاخلال والانهاء|انهاء العقد|فسخ العقد/, weak: /انهاء|فسخ|اخلاء/ }
    ];
    function topicOf(t) {
      var n = norm(t), out = {};
      TOPICS.forEach(function (tp) {
        var s = 0;
        if (tp.strong.test(n)) s += 3;
        var wm = n.match(tp.weak);
        if (wm) s += wm.length;
        if (s) out[tp.id] = s;
      });
      return out;
    }
    var headingTopics = {};
    model.clauses.forEach(function (c) { headingTopics[c.num] = topicOf(c.heading); });

    /* تكرار الموضوع نفسه في بندين مختلفين */
    var topicWhere = {};
    paras.forEach(function (p) {
      var sc = topicOf(p.text);
      Object.keys(sc).forEach(function (id) {
        if (sc[id] < 3) return;                 /* مطابقة قوية فقط */
        topicWhere[id] = topicWhere[id] || [];
        topicWhere[id].push(p);
      });
    });
    ['amendment', 'invalidity', 'assignment'].forEach(function (tid) {
      var all = topicWhere[tid];
      if (!all || all.length < 2) return;
      var clauseIds = {};
      all.forEach(function (p) { clauseIds[p.clause] = 1; });
      var nClauses = Object.keys(clauseIds).length;
      var tp = TOPICS.filter(function (x) { return x.id === tid; })[0];
      push(mk('duplicate.topic.' + tid, 2, 'موضوع «' + tp.label + '» مكرر في ' + (nClauses > 1 ? nClauses + ' بنود' : 'البنود نفسها'),
        all.map(refOf).join('، '), clip(all[all.length - 1].text, 200),
        'الموضوع الواحد موزع على أكثر من بند بصياغتين. عند التعديل يُعدّل أحدهما ويبقى الآخر نافذًا.',
        'اجمع الموضوع في بند واحد، أو أرجِع البنود الأخرى إليه بالإحالة.'));
    });

    /* بند في غير موضعه: موضوعه يخالف عنوان بنده ويطابق بندًا آخر */
    paras.forEach(function (p) {
      var here = headingTopics[p.clause] || {};
      if (!Object.keys(here).length) return;      /* بند بلا موضوع محدد: لا نحكم على موضع الفقرة */
      var sc = topicOf(p.text);
      var best = null;
      Object.keys(sc).forEach(function (k) { if (sc[k] >= 5 && (!best || sc[k] > sc[best])) best = k; });
      if (!best) return;
      if (here[best]) return;                    /* الموضوع يخص بند الفقرة نفسها */
      /* إن كانت الفقرة تمس موضوع بندها ولو بكلمة، فهي في موضعها */
      var touchesOwn = Object.keys(here).some(function (tid) {
        var tp = TOPICS.filter(function (x) { return x.id === tid; })[0];
        return tp && tp.weak.test(norm(p.text));
      });
      if (touchesOwn) return;
      var belongsTo = null;
      Object.keys(headingTopics).forEach(function (cn) {
        if (String(cn) !== String(p.clause) && headingTopics[cn][best]) belongsTo = cn;
      });
      if (!belongsTo) return;
      var tp2 = TOPICS.filter(function (x) { return x.id === best; })[0];
      push(mk('misplaced.' + p.clause + '-' + (p.sub || 0), 2, 'نص في غير موضعه: «' + tp2.label + '» داخل بند «' + (model.clauses.filter(function (c) { return String(c.num) === String(p.clause); })[0] || {}).heading + '»',
        refOf(p), clip(p.text, 220),
        'موضوع هذه الفقرة يخص البند ' + toArabicNum(parseInt(belongsTo, 10)) + '، لا بندها. البند في غير موضعه يُسقط من الحساب عند قراءة العقد بندًا بندًا، ويُقرأ على أنه استثناء من موضوع آخر.',
        'انقل الفقرة إلى بندها الذي يخص موضوعها، أو اجعلها بندًا مستقلًا بعنوانه.'));
    });

    /* تعارضات شائعة بين بندين */
    var CONFLICTS = [
      {
        id: 'silence',
        title: 'تعارض في أثر السكوت',
        a: /(يعد|يعتبر)\s+السكوت\s+(قبولا|موافقه)|السكوت\s+(قبولا|موافقه)|عدم الرد[^.]{0,30}(يعد|يعتبر)[^.]{0,10}(قبولا|موافقه)/,
        b: /السكوت[^.]{0,30}(عدم موافقه|لا يعد موافقه|لا يعد قبولا)/,
        why: 'العقد يجعل السكوت موافقة في موضع، وعدم موافقة في موضع آخر. النتيجة تعتمد على البند الذي يُقرأ أولًا.',
        fix: 'اختر قاعدة واحدة للسكوت، وطبّقها في كل البنود التي تتحدث عن الاعتماد أو الموافقة.'
      },
      {
        id: 'renewal',
        title: 'تعارض في التجديد',
        a: /يتجدد[^.]{0,40}تلقائيا|يعد مجددا تلقائيا/,
        b: /لا يتجدد[^.]{0,50}(الا|بموافقه كتابيه)/,
        why: 'بند يقول بالتجديد التلقائي، وبند آخر يشترط موافقة كتابية. التجديد التلقائي قد يربطك لسنة أخرى بغير قصد.',
        fix: 'اختر: تجديد تلقائي مع مدة إخطار لعدم التجديد، أو تجديد بموافقة كتابية فقط.'
      },
      {
        id: 'liability',
        title: 'تعارض في حدود المسؤولية',
        a: /مسؤوليه غير محدوده|دون حد اقصي للمسؤوليه/,
        b: /لا تتجاوز المسؤوليه|حد اقصي للمسؤوليه|بما لا يجاوز/,
        why: 'العقد يذكر مسؤولية غير محدودة في موضع، وسقفًا للمسؤولية في موضع آخر.',
        fix: 'احتفظ بسقف واحد واضح، واذكر الاستثناءات منه صراحة (الغش، الخطأ الجسيم، حقوق الغير).'
      },
      {
        id: 'payment',
        title: 'تعارض في توقيت السداد',
        a: /الدفع بعد (الاستلام|التسليم|القبول)/,
        b: /(دفعه مقدمه|مقدما|سلفه|قبل (البدء|التنفيذ|التسليم))/,
        why: 'بند يقول بالدفع بعد الاستلام، وآخر يطلب مبلغًا مقدمًا. هذا أول ما يُنازع فيه عند التأخر.',
        fix: 'رتب السداد في جدول واحد: ما يُدفع مقدمًا (إن وجد)، وما يُستحق عند كل مرحلة، وما يُحجز حتى القبول.'
      },
      {
        id: 'exclusive',
        title: 'تعارض بين الحصرية وحرية التعاقد',
        a: /(^|\s)حصري(\s|$)|بصفه حصريه|حصريا(\s|$)|لا يجوز له التعاقد مع الغير/,
        b: /غير حصري|غير حصريه|يجوز له التعاقد مع الغير|لا يمنع من التعاقد/,
        why: 'العقد يمنح حقًا حصريًا في موضع، وينفيه في موضع آخر. الطرف الآخر سيتمسك بما ينفعه.',
        fix: 'حدد نطاق الحصرية: الموضوع، والمدة، والنطاق الجغرافي، ثم احذف النص المخالف.'
      }
    ];
    var ntextNoNeg = ntext.replace(/غير حصري/g, ' ').replace(/غير الحصريه/g, ' ');
    CONFLICTS.forEach(function (c) {
      var src = (c.id === 'exclusive') ? ntextNoNeg : ntext;
      if (c.a.test(src) && c.b.test(ntext)) {
        push(mk('conflict.' + c.id, 3, c.title, '', '', c.why, c.fix));
      }
    });

    /* ---------- ٩) الإحالات ---------- */
    var refs = [];
    findAll(/(?:ال|لل|بال)(?:بند|ماده)\s+([٠-٩0-9]{1,2})(?:\s*[\-–]\s*([٠-٩0-9]{1,2}))?/g, raw).forEach(function (h) {
      refs.push({ clause: parseInt(latinDigits(h.m[1]), 10), sub: h.m[2] ? parseInt(latinDigits(h.m[2]), 10) : null, raw: h.m[0] });
    });
    /* إحالات بالحروف: «البند التاسع عشر» */
    var ordKeys = Object.keys(ORD).sort(function (x, y) { return y.length - x.length; });
    var ordRe = new RegExp('(?:ال|لل|بال)(?:بند|ماده)\\s+((?:' + ordKeys.map(function (k) { return k.replace(/[.*+?^\${}()|[\]\\]/g, '\\$&'); }).join('|') + '))', 'g');
    findAll(ordRe, normLight(raw)).forEach(function (h) {
      var n = ORD[h.m[1]];
      if (n) refs.push({ clause: n, sub: null, raw: 'البند ' + h.m[1] });
    });
    var missingRefs = {}, missingList = [];
    refs.forEach(function (r) {
      var ok = !!clauseNums[r.clause];
      if (ok && r.sub) ok = !!subKeys[r.clause + '-' + r.sub];
      if (!ok && !missingRefs[r.raw]) { missingRefs[r.raw] = 1; missingList.push(r); }
    });
    if (model.clauses.length >= 3) {
      missingList.slice(0, 4).forEach(function (r, i) {
        push(mk('ref.missing.' + i, 3, 'إحالة إلى ' + r.raw + ' غير موجود',
          '', clip(sentenceAround(raw, raw.indexOf(r.raw), r.raw.length), 220),
          'العقد يحيل إلى بند لا وجود له في النص. القارئ لن يجد ما أُحيل إليه، وقد يُسقط البند المحيل بكامله.',
          'إما أن تضيف البند المشار إليه، أو تصحح رقم الإحالة إلى البند الصحيح.'));
      });
    }
    var annexRefs = findAll(/الملحق\s*(?:رقم)?\s*[\(（]\s*([٠-٩0-9]{1,2})\s*[\)）]/g, raw).length;
    var annexHeading = /(^|\n)\s*(ال)?ملحق\b|ملاحق العقد|الملحق رقم/.test(raw);
    if (annexRefs >= 2 && !annexHeading) {
      push(mk('annex.ref_missing', 2, 'إحالة إلى ملحق غير موجود',
        '', '',
        'النص يحيل مرات إلى ملحق رقم (...)، لكن لا يوجد في ما لصقته نص لهذا الملحق. الجزء الذي يحمل التفاصيل غائب.',
        'أرفق نص الملحق مع العقد، واكتب فيه ما أُحيل إليه: النطاق، والمواعيد، والمبالغ، والمدد.'));
    }

    /* ---------- ١٠) الأرقام والمبالغ ---------- */
    var pairs = findAll(/((?:[\u0621-\u064A]+\s+){1,4})[\(（]\s*([٠-٩0-9]{1,9})\s*[\)）]/g, raw);
    var mismatchCount = 0;
    pairs.forEach(function (h) {
      var numWord = parseArabicNumber(h.m[1]);
      var digit = parseInt(latinDigits(h.m[2]), 10);
      if (numWord !== null && numWord !== digit && mismatchCount < 3) {
        mismatchCount++;
        push(mk('amount.mismatch.' + mismatchCount, 2, 'الرقم بالحروف لا يطابق الرقم بالأرقام',
          '', clip(h.m[0], 160),
          'المبلغ أو المدة مكتوبان بصيغتين متخالفتين. عند النزاع يُرجَّح الأقل في بعض القضاءات، أو يُحال إلى تفسير.',
          'اجعل الصيغتين متطابقتين، واكتب المبلغ بالحروف والأرقام معًا: «... (فقط ... لا غير)».'));
      }
    });
    if (/(بالعمله|العملة)\s*(\.{4,}|…|ـ{3,})/.test(raw) && !/(جنيه|ريال|درهم|دينار|دولار|يورو|ريال|ليره|شيكل)/.test(norm(raw))) {
      push(mk('amount.currency_blank', 2, 'نوع العملة غير محدد',
        '', '',
        'العقد يترك العملة فارغة. المبلغ بلا عملة قد يُنازع في قيمته عند اختلاف العملات.',
        'اكتب العملة صريحة بجانب المبلغ، مرة واحدة على الأقل، وأحل إليها في بقية البنود.'));
    }
    var hasArDigits = /[٠-٩]/.test(raw), hasLatDigits = /[0-9]/.test(raw);
    if (hasArDigits && hasLatDigits) {
      push(mk('number.mixed_digits', 0, 'أرقام عربية وأرقام لاتينية في النص نفسه',
        '', '',
        'خلط «١٢» و«12» في العقد الواحد لا يغيّر المعنى، لكنه يُصعّب المراجعة ويُضعف الانطباع.',
        'اختر صيغة واحدة للأرقام في كل العقد.'));
    }

    /* ---------- ١١) البنية ---------- */
    var nums = model.clauses.map(function (c) { return c.num; });
    if (nums.length >= 4) {
      var maxN = Math.max.apply(null, nums);
      var seen = {}, dups = [], gaps = [];
      nums.forEach(function (n) { if (seen[n]) dups.push(n); seen[n] = 1; });
      for (var k = 1; k <= maxN; k++) if (!seen[k]) gaps.push(k);
      if (dups.length) {
        push(mk('structure.dup_number', 2, 'رقم بند مكرر: ' + dups.map(toArabicNum).join('، '),
          '', '',
          'بندان بالرقم نفسه. الإحالة إلى هذا الرقم تصبح ملتبسة.',
          'أعد ترقيم البنود بالتسلسل، وحدّث الإحالات إليها.'));
      }
      if (gaps.length && gaps.length <= 3) {
        push(mk('structure.numbering_gap', 2, 'ترقيم البنود فيه فجوة: ' + gaps.map(toArabicNum).join('، '),
          '', '',
          'ترقيم البنود يقفز أرقامًا. الفجوة تُشعر القارئ أن بندًا سقط من النسخة التي بيده.',
          'أعد الترقيم بالتسلسل من غير قفز.'));
      }
      var empty = model.clauses.filter(function (c) { return c.paragraphs.every(function (p) { return words(p.text) < 6; }); });
      if (empty.length) {
        push(mk('structure.empty_clause', 2, 'بند بعنوان بلا نص',
          empty.map(function (c) { return 'البند ' + toArabicNum(c.num); }).join('، '), '',
          'بند بعنوان فقط، بلا حكم. العنوان يوحي بالتزام غير مكتوب.',
          'اكتب حكم البند، أو احذف العنوان إن لم يكن له نص.'));
      }
    }
    var annexInline = paras.filter(function (p) { return /الملحق رقم\s*[\(（]\s*[٠-٩0-9]{1,2}\s*[\)）]\s*:/.test(p.text) && words(p.text) > 25; });
    if (annexInline.length) {
      push(mk('structure.annex_inline', 2, 'نص الملحق مدسوس داخل بند',
        refOf(annexInline[0]), clip(annexInline[0].text, 220),
        'نص الملحق جاء داخل بند مرقّم، فاختلط حكم البند بقائمة الملحق. الملحق يجب أن يكون قسمًا مستقلًا بعد البنود.',
        'افصل الملحق في قسم مستقل بعنوانه، وأبقِ في البند الإحالة إليه فقط.'));
    }
    var longParas = paras.filter(function (p) { return words(p.text) > 160; });
    if (longParas.length) {
      push(mk('clause.too_long', 1, 'بنود طويلة يصعب ردّها عند النزاع',
        longParas.slice(0, 3).map(refOf).join('، '), clip(longParas[0].text, 200),
        'الفقرة الطويلة تجمع أكثر من حكم في نص واحد، فيصعب تحديد أي حكم أُخِل به.',
        'قسّم كل فقرة إلى فقرات مرقّمة، كل فقرة بحكم واحد.'));
    }

    /* ---------- ١٢) بنود أساسية غائبة ---------- */
    var docType = 'general';
    var TYPE_HINTS = [
      { t: 'lease', re: /العين المؤجره|(^|\s)مستاجر|(^|\s)مؤجر|اجره شهريه|مده الاجاره/ },
      { t: 'employment', re: /صاحب العمل|عقد العمل|(^|\s)الموظف|(^|\s)العامل(\s|$)|الراتب|الاجر الشهري/ },
      { t: 'partnership', re: /الشراكه|(^|\s)الشريك(\s|$)|الارباح والخسائر/ },
      { t: 'services', re: /نطاق الخدمات|مقدم الخدمات|المخرجات|مقابل مالي/ },
      { t: 'nda', re: /الطرف المفصح|عدم الافصاح/ }
    ];
    for (var ti = 0; ti < TYPE_HINTS.length; ti++) {
      if (TYPE_HINTS[ti].re.test(ntext)) { docType = TYPE_HINTS[ti].t; break; }
    }

    /* بند من نوع عقد آخر: جملة بمفردات عقد مختلف */
    var CROSS = {
      lease: /نطاق العمل|معايير القبول|المخرجات|أوامر التغيير|إنجاز ما يقابله|تسليم الأعمال|ساعات العمل|الراتب/,
      services: /العين المؤجره|اجره المثل|اخلاء العين|الضمان التاجيري/,
      employment: /العين المؤجره|المخرجات المطلوبه/,
      nda: /العين المؤجره|المخرجات المطلوبه|الراتب/,
      partnership: /العين المؤجره|المخرجات المطلوبه/
    };
    if (CROSS[docType]) {
      var crossHits = paras.filter(function (p) { return CROSS[docType].test(norm(p.text)) || CROSS[docType].test(normLight(p.text)); });
      if (crossHits.length) {
        push(mk('clause.cross_type', 2, 'جملة بمفردات نوع عقد آخر',
          crossHits.slice(0, 2).map(refOf).join('، '), clip(crossHits[0].text, 220),
          'النص يحمل مفردات عقد من نوع آخر (نقلًا من نموذج آخر). القارئ سيسأل عن التزام لا وجود له في هذا العقد، وقد يُقرأ على أنه واجب.',
          'احذف الجملة أو أعد صياغتها بمفردات هذا العقد.'));
      }
    }

    var CORE = [
      { re: /سريه/, label: 'السرية' },
      { re: /قوه قاهره/, label: 'القوة القاهرة' },
      { re: /بطلان|بطل بند|تعذر تنفيذه/, label: 'البطلان الجزئي' },
      { re: /تعديل|يستكمل/, label: 'تعديل العقد' },
      { re: /(الملكيه|ملكيه|حقوق).{0,3}(الفكريه|فكريه)|حقوق الملكيه/, label: 'الملكية الفكرية' },
      { re: /مسؤوليه|تعويض/, label: 'المسؤولية والتعويض' }
    ];
    var missingCore = CORE.filter(function (c) {
      if (docType === 'lease' && c.label === 'الملكية الفكرية') return false;
      return !has(c.re);
    }).map(function (c) { return c.label; });
    if (missingCore.length && model.clauses.length >= 3) {
      push(mk('coverage.missing', 1, 'بنود متعارف عليها غير موجودة: ' + missingCore.join('، '),
        '', '',
        'هذه بنود ترد في أغلب العقود المكتوبة بيد محترف. غيابها ليس عيبًا في ذاته، لكنه يترك ثغرات تُملأ عند النزاع.',
        'قيّم إن كان العقد يحتاج كل واحد منها بحسب موضوعه، وأضف ما يحتاجه فعلًا.'));
    }

    /* ---------- ١٣) الفراغات ---------- */
    if (blanks > 0) {
      push(mk('blanks.count', 0, 'فراغات تحتاج تعبئة قبل التوقيع: ' + blanks,
        '', '',
        'النقاط الطويلة في النص خانات تُملأ. كل خانة تُترك فارغة تتحول إلى تقدير من ينازعك.',
        'املأ كل خانة قبل التوقيع، أو اشطبها إن لم تكن لازمة، ولا توقّع على عقد به فراغات.'));
    }

    /* ---------- تجميع ---------- */
    var order = { 3: 0, 2: 1, 1: 2, 0: 3 };
    findings.sort(function (x, y) { return order[x.severity] - order[y.severity]; });

    var counts = { high: 0, mid: 0, low: 0, note: 0 };
    findings.forEach(function (f) {
      if (f.severity === 3) counts.high++;
      else if (f.severity === 2) counts.mid++;
      else if (f.severity === 1) counts.low++;
      else counts.note++;
    });

    var verdict;
    if (counts.high >= 3) verdict = { level: 'risk', label: 'لا توقّع قبل الإصلاح', text: 'النص فيه عيوب جوهرية في البنود التي يُبتنى عليها التنفيذ: الأطراف، أو التوقيع، أو القانون، أو الجزاء.' };
    else if (counts.high >= 1) verdict = { level: 'warn', label: 'يحتاج تعديلًا قبل التوقيع', text: 'النص مقروء، لكن فيه موضعًا أو أكثر يفتح نزاعًا محتملًا. أصلحه قبل التوقيع.' };
    else if (counts.mid >= 3) verdict = { level: 'warn', label: 'مراجعة قبل التوقيع', text: 'لا عيب جوهري في البنية، لكن التفاصيل تحتاج ضبطًا: مدة، أو رقم، أو صياغة التزام.' };
    else verdict = { level: 'ok', label: 'لم نجد عيبًا جوهريًا', text: 'النص يحمل العناصر الأساسية. هذا لا يعني خلوّه من المخاطر؛ راجع البنود التي تخص التزاماتك أنت.' };

    return {
      ok: true,
      stats: {
        chars: raw.length,
        words: totalWords,
        clauses: model.clauses.length,
        paragraphs: paras.length,
        blanks: blanks
      },
      counts: counts,
      verdict: verdict,
      findings: findings
    };
  }

  return { analyze: analyze, parse: parse, _internal: { norm: norm, tokens: tokens, parseArabicNumber: parseArabicNumber, ORD: ORD } };
});
