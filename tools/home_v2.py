# -*- coding: utf-8 -*-
"""إضافة شريط الأرقام وقسم «نطاق عملنا» وأيقونة X في الفوتر (الرئيسية)."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX = os.path.join(ROOT, 'index.html')
CSS = os.path.join(ROOT, 'assets', 'css', 'style.css')
MARK = 'ac-stats 2026-12-25'

CSS_BLOCK = """
/* ===== ac-stats 2026-12-25: stats bar + scope + social ===== */
.ac-stats{display:grid;grid-template-columns:repeat(2,1fr);gap:12px;margin:22px 0 6px}
@media(min-width:760px){.ac-stats{grid-template-columns:repeat(4,1fr);gap:16px}}
.ac-stat{background:#F6F2EA;border:1px solid rgba(18,38,58,.08);border-radius:14px;padding:18px 14px;text-align:center}
.ac-stat b{display:block;font-size:42px;line-height:1.05;font-weight:800;color:#12263A;letter-spacing:-1px}
@media(min-width:900px){.ac-stat b{font-size:60px}}
.ac-stat span{display:block;margin-top:6px;font-size:14px;color:#4A5A6A;line-height:1.5}
.ac-scope{margin:26px 0 8px}
.ac-scope h2{margin-bottom:10px}
.ac-scope p{margin:0 0 10px;line-height:1.85}
.ac-scope ul{list-style:none;padding:0;margin:14px 0 0;display:grid;gap:10px}
@media(min-width:760px){.ac-scope ul{grid-template-columns:repeat(2,1fr);gap:10px 22px}}
.ac-scope li{position:relative;padding-inline-start:26px;line-height:1.7;font-size:15.5px}
.ac-scope li:before{content:"";position:absolute;inset-inline-start:6px;top:.62em;width:8px;height:8px;border-radius:50%;background:#B08D57}
.ac-social{display:flex;gap:10px;margin-top:14px}
.ac-social a{display:inline-flex;align-items:center;justify-content:center;width:40px;height:40px;border-radius:50%;
  background:rgba(246,242,234,.1);border:1px solid rgba(246,242,234,.25);color:#F6F2EA}
.ac-social a:hover,.ac-social a:focus-visible{background:rgba(217,184,124,.22);color:#D9B87C}
.ac-social svg{width:20px;height:20px;fill:currentColor}
"""

STATS = ('<div class="ac-stats" role="list">'
         '<div class="ac-stat" role="listitem"><b>+٢٠</b><span>سنة خبرة</span></div>'
         '<div class="ac-stat" role="listitem"><b>+١٠٠٠</b><span>عقد تمت صياغته</span></div>'
         '<div class="ac-stat" role="listitem"><b>٤٨</b><span>ساعة للتسليم</span></div>'
         '<div class="ac-stat" role="listitem"><b>١٧</b><span>خدمة تعاقدية</span></div>'
         '</div>')

SCOPE = ('<section class="ac-scope"><h2>نطاق عملنا</h2>'
         '<p>نكتب ونراجع العقود والاتفاقيات والمخاطبات القانونية للشركات والأفراد، عن بُعد وبصياغة مبنية على تفاصيلك أنت لا على قالب جاهز.</p>'
         '<p>النطاق الذي نعمل فيه واضح، ولو كان طلبك خارجه نقول لك ذلك من البداية.</p>'
         '<ul>'
         '<li><strong>العقود التجارية:</strong> بيع وتوزيع وتوريد ووساطة وامتياز.</li>'
         '<li><strong>عقود العمل:</strong> دوام كامل وجزئي ومؤقت وعقود استشارات.</li>'
         '<li><strong>عقود الخدمات والمقاولات:</strong> نطاق ومخرجات ودفعات وتسليم.</li>'
         '<li><strong>مذكرات التفاهم والشراكة:</strong> حصص وإدارة وتوزيع أرباح وخروج.</li>'
         '<li><strong>المواقع والتطبيقات والعقود الإدارية:</strong> برمجة وصيانة وإدارة حسابات.</li>'
         '<li><strong>المراجعة والتعديل:</strong> مراجعة عقد قائم وتعديله قبل التوقيع.</li>'
         '<li><strong>المخاطبات القانونية:</strong> خطاب وإنذار وإخطار وتظلم واسترحام.</li>'
         '</ul></section>')

X_ICON = ('<div class="ac-social"><a href="https://x.com/contractattorny" target="_blank" rel="noopener" '
          'aria-label="حساب محامي عقود على X">'
          '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg></a></div>')


def main():
    s = open(IDX, encoding='utf-8').read()
    changed = []

    if 'ac-stats' not in s:
        anchor = '<section>\n      <h2>الخدمات</h2>'
        i = s.find(anchor)
        if i < 0:
            anchor = '<h2>الخدمات</h2>'
            i = s.find(anchor)
            i = s.rfind('<section', 0, i)
        s = s[:i] + STATS + '\n' + SCOPE + '\n    ' + s[i:]
        changed.append('stats+scope')

    if 'ac-social' not in s:
        j = s.find('</div>', s.find('<p class="note">'))
        if j > 0:
            s = s[:j] + X_ICON + s[j:]
            changed.append('social')

    if changed:
        open(IDX, 'w', encoding='utf-8').write(s)

    c = open(CSS, encoding='utf-8').read()
    if MARK not in c:
        open(CSS, 'w', encoding='utf-8').write(c.rstrip() + '\n' + CSS_BLOCK)
        changed.append('css')

    print('changed=%s' % ','.join(changed) if changed else 'no change')


if __name__ == '__main__':
    main()

# ---- قسم «لماذا تختار التعامل معنا» (أمر المالك ٢٥ ديسمبر: ٥ أسباب بخط كبير) ----
WHY = [
    ('خبرة +٢٠ سنة', 'صياغة ومراجعة العقود، قيد نقض، وعضوية نقابة المحامين المصرية، وماجستير في القانون.',
     '<path d="M12 3l7 3v5c0 5-3 8-7 10-4-2-7-5-7-10V6z"/><path d="M9 12l2 2 4-4"/>'),
    ('+١٠٠٠ عقد تمت صياغته', 'أكثر من ألف عقد صيغ وراجع فعليًا لشركات وأفراد.',
     '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/><path d="M9 14l2 2 4-4"/>'),
    ('الدفع بعد التسليم والقبول', 'تستلم المسودة أولًا، والدفع بعد أن تقبلها — لا قبل ذلك.',
     '<circle cx="12" cy="12" r="8"/><path d="M9 12.5l2 2 4-4.5"/>'),
    ('تعديلات لحد القبول', 'ترسل ملاحظاتك مكتوبة ونعدّل حتى تقبل النسخة، دون مقابل إضافي.',
     '<path d="M4 16.5 15 5.5l3.5 3.5L7.5 20H4z"/>'),
    ('سرية كاملة', 'بيانات العقد وأسماء الأطراف لا تُنشر ولا تُتشارك مع أي طرف آخر.',
     '<rect x="5" y="10.5" width="14" height="9" rx="2"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5"/>'),
]

WHY_CSS = """
/* ac-why 2026-12-25 */
.hb-sec .hb-card .hb-t{font-size:22px;line-height:1.3}
@media(min-width:900px){.hb-sec .hb-card .hb-t{font-size:28px}}
.hb-sec .hb-card .hb-ic svg{width:40px;height:40px}
.hb-sec .hb-card .hb-d{font-size:15.5px;line-height:1.8}
.hb-sec .hb-head h2{font-size:26px}
@media(min-width:900px){.hb-sec .hb-head h2{font-size:34px}}
"""


def apply_why():
    s = open(IDX, encoding='utf-8').read()
    if 'ac-why' in s:
        print('why already present')
        return
    key = '<h2>لماذا تختار التعامل معنا؟</h2>'
    i = s.find(key)
    if i < 0:
        key = '<h2>لماذا تختار التعامل معنا</h2>'
        i = s.find(key)
    if i < 0:
        print('why anchor not found')
        return
    start = s.rfind('<section', 0, i)
    end = s.find('</section>', i) + len('</section>')
    cards = ''.join(
        '<article class="hb-card"><div class="hb-top"><span class="hb-ic"><svg viewBox="0 0 24 24" fill="none" '
        'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        + icon + '</svg></span><h3 class="hb-t">' + t + '</h3></div><p class="hb-d">' + d + '</p></article>'
        for t, d, icon in WHY)
    block = ('<section class="hb-sec ac-why"><div class="hb-head"><h2>لماذا تختار التعامل معنا</h2></div>'
             '<div class="hb-grid hb-5">' + cards + '</div></section>')
    s = s[:start] + block + s[end:]
    open(IDX, 'w', encoding='utf-8').write(s)
    c = open(CSS, encoding='utf-8').read()
    if 'ac-why 2026-12-25' not in c:
        open(CSS, 'w', encoding='utf-8').write(c.rstrip() + '\n' + WHY_CSS)
    print('why replaced')


if __name__ == '__main__':
    main()
    apply_why()

HEAD_RENAME = [('<h2>الخدمات</h2>', '<h2>أبرز الخدمات</h2>')]


def rename_heading():
    s = open(IDX, encoding='utf-8').read()
    n = 0
    for a, b in HEAD_RENAME:
        if a in s and b not in s:
            s = s.replace(a, b, 1)
            n += 1
    if n:
        open(IDX, 'w', encoding='utf-8').write(s)
    print('heading_renamed=%d' % n)


if __name__ == '__main__':
    rename_heading()
