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
