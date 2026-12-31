/* إشعار الكوكيز — عربي RTL، يخزّن الاختيار ويشغّل سكربتات الإعلانات/التحليلات بعد الموافقة فقط */
(function () {
  var KEY = 'ac-consent-v1';
  var root = document.documentElement;
  var css = [
    '.ac-c{position:fixed;inset-inline:0;bottom:0;z-index:2147483000;background:#12263A;color:#F6F2EA;',
    'font-family:"Noto Kufi Arabic","Tajawal",system-ui,sans-serif;direction:rtl;text-align:right;',
    'padding:14px 16px;box-shadow:0 -6px 24px rgba(0,0,0,.22);border-top:2px solid #B08D57}',
    '.ac-c p{margin:0 0 10px;font-size:13.5px;line-height:1.75}',
    '.ac-c a{color:#D8B95C;text-decoration:underline}',
    '.ac-row{display:flex;gap:8px;flex-wrap:wrap}',
    '.ac-b{font:inherit;font-size:13px;font-weight:800;border-radius:999px;padding:9px 18px;cursor:pointer;border:1px solid #B08D57}',
    '.ac-ok{background:#B08D57;color:#12263A}',
    '.ac-set{background:transparent;color:#F6F2EA}',
    '.ac-panel{display:none;margin-top:12px;border-top:1px solid rgba(246,242,234,.25);padding-top:12px}',
    '.ac-panel.on{display:block}',
    '.ac-g{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:0 0 10px}',
    '.ac-g span{font-size:13px;line-height:1.6}',
    '.ac-g small{display:block;opacity:.75;font-size:11.5px}',
    '.ac-sw{position:relative;flex:0 0 46px;width:46px;height:26px;border-radius:999px;background:rgba(246,242,234,.28);border:0;cursor:pointer;transition:background .15s}',
    '.ac-sw[aria-checked="true"]{background:#B08D57}',
    '.ac-sw[disabled]{opacity:.55;cursor:not-allowed}',
    '.ac-sw i{position:absolute;top:3px;inset-inline-start:3px;width:20px;height:20px;border-radius:50%;background:#fff;transition:transform .15s}',
    '.ac-sw[aria-checked="true"] i{transform:translateX(-20px)}',
    'body.ac-c-open .kg-wa,body.ac-c-open .wafloat,body.ac-c-open .sticky-cta{bottom:calc(var(--ac-h,140px) + 12px)!important}',
    '@media(max-width:520px){.ac-c{padding:12px 14px}.ac-c p{font-size:13px}}'
  ].join('');
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  function get() { try { return JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (e) { return null; } }
  function save(o) { try { localStorage.setItem(KEY, JSON.stringify(o)); } catch (e) {} }

  function activate(groups) {
    var list = document.querySelectorAll('script[data-consent][type="text/plain"]');
    for (var i = 0; i < list.length; i++) {
      var s = list[i];
      if (groups.indexOf(s.getAttribute('data-consent')) < 0) continue;
      var n = document.createElement('script');
      for (var j = 0; j < s.attributes.length; j++) {
        var a = s.attributes[j];
        if (a.name === 'type' || a.name === 'data-consent') continue;
        n.setAttribute(a.name, a.value);
      }
      if (s.textContent.replace(/\s/g, '')) n.textContent = s.textContent;
      s.parentNode.replaceChild(n, s);
    }
    if (groups.indexOf('analytics') >= 0) { loadClarity(); trackClicks(); }
  }

  function loadClarity() {
    if (window.clarity) return;
    (function (c, l, a, r, i, t, y) {
      c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); };
      t = l.createElement(r); t.async = 1; t.src = 'https://www.clarity.ms/tag/' + i;
      y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y);
    })(window, document, 'clarity', 'script', 'zrukkokjlw');
  }

  function trackClicks() {
    if (window.__acClickTrack) return;
    window.__acClickTrack = true;
    document.addEventListener('click', function (e) {
      var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
      if (!a || !window.clarity) return;
      var h = a.getAttribute('href') || '';
      var ev = h.indexOf('wa.me/') > -1 ? 'wa_click' : (h.indexOf('mailto:') === 0 ? 'email_click' : '');
      if (!ev) return;
      try { window.clarity('set', 'page', location.pathname); window.clarity('event', ev); } catch (err) {}
    }, true);
  }

  function build() {
    var bar = document.createElement('div');
    bar.className = 'ac-c'; bar.id = 'ac-consent'; bar.setAttribute('role', 'dialog');
    bar.setAttribute('aria-label', 'إشعار الكوكيز');
    bar.innerHTML = '<p>نستخدم كوكيز لتشغيل الموقع وعرض الإعلانات وقياس الزيارات. تفاصيل أكثر في <a href="/privacy.html">سياسة الخصوصية</a>.</p>' +
      '<div class="ac-row"><button class="ac-b ac-ok" type="button" data-act="ok">موافق</button>' +
      '<button class="ac-b ac-set" type="button" data-act="set" aria-expanded="false">إعدادات</button></div>' +
      '<div class="ac-panel" id="ac-panel">' +
      '<div class="ac-g"><span>ضرورية<small>تشغيل الموقع — مقفولة دائمًا</small></span><button class="ac-sw" type="button" aria-checked="true" aria-label="ضرورية" disabled><i></i></button></div>' +
      '<div class="ac-g"><span>إعلانات<small>Google AdSense · Adsterra</small></span><button class="ac-sw" type="button" data-g="ads" aria-checked="true" aria-label="إعلانات"><i></i></button></div>' +
      '<div class="ac-g"><span>تحليلات<small>Microsoft Clarity · Counter.dev · GoatCounter</small></span><button class="ac-sw" type="button" data-g="analytics" aria-checked="true" aria-label="تحليلات"><i></i></button></div>' +
      '<div class="ac-row"><button class="ac-b ac-ok" type="button" data-act="save">حفظ الاختيار</button></div></div>';
    document.body.appendChild(bar);
    document.body.classList.add('ac-c-open');
    var h = bar.getBoundingClientRect().height;
    root.style.setProperty('--ac-h', Math.round(h) + 'px');
    bar.addEventListener('click', function (e) {
      var t = e.target.closest('[data-act],[data-g]'); if (!t) return;
      var act = t.getAttribute('data-act');
      if (act === 'set') {
        var p = document.getElementById('ac-panel');
        var on = p.classList.toggle('on');
        t.setAttribute('aria-expanded', on ? 'true' : 'false');
        root.style.setProperty('--ac-h', Math.round(bar.getBoundingClientRect().height) + 'px');
        return;
      }
      if (act === 'ok') { finish({ ads: true, analytics: true }); return; }
      if (act === 'save') {
        var o = { ads: false, analytics: false };
        var sws = bar.querySelectorAll('[data-g]');
        for (var i = 0; i < sws.length; i++) o[sws[i].getAttribute('data-g')] = sws[i].getAttribute('aria-checked') === 'true';
        finish(o); return;
      }
      var g = t.getAttribute('data-g');
      if (g) t.setAttribute('aria-checked', t.getAttribute('aria-checked') === 'true' ? 'false' : 'true');
    });
  }

  function finish(o) {
    save(o);
    var groups = ['necessary'];
    if (o.ads) groups.push('ads');
    if (o.analytics) groups.push('analytics');
    activate(groups);
    var b = document.getElementById('ac-consent');
    if (b) b.parentNode.removeChild(b);
    document.body.classList.remove('ac-c-open');
    root.style.removeProperty('--ac-h');
  }

  function start() {
    var c = get();
    if (c) { var g = ['necessary']; if (c.ads) g.push('ads'); if (c.analytics) g.push('analytics'); activate(g); return; }
    build();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
