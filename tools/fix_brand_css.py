# -*- coding: utf-8 -*-
"""إصلاح: إضافة CSS الأقسام الجديدة + إزالة تكرار اسم البراند + لوجو فاتح في الهيدر."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = os.path.join(ROOT, 'assets', 'css', 'style.css')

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

WHY_CSS = """
/* ac-why 2026-12-25 */
.hb-sec .hb-card .hb-t{font-size:22px;line-height:1.3}
@media(min-width:900px){.hb-sec .hb-card .hb-t{font-size:28px}}
.hb-sec .hb-card .hb-ic svg{width:40px;height:40px}
.hb-sec .hb-card .hb-d{font-size:15.5px;line-height:1.8}
.hb-sec .hb-head h2{font-size:26px}
@media(min-width:900px){.hb-sec .hb-head h2{font-size:34px}}
"""


def main():
    c = open(CSS, encoding='utf-8').read()
    add = ''
    if 'ac-stats 2026-12-25' not in c:
        add += CSS_BLOCK
    if 'ac-why 2026-12-25' not in c:
        add += WHY_CSS
    if add:
        open(CSS, 'w', encoding='utf-8').write(c.rstrip() + '\n' + add)
        print('css added')

    changed = 0
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [d for d in dn if d not in ('.git', 'node_modules', 'assets')]
        for f in fn:
            if not f.endswith('.html'):
                continue
            p = os.path.join(dp, f)
            t = open(p, encoding='utf-8', errors='replace').read()
            t2 = t.replace('<span class="brand-name">محامي عقود</span>',
                           '<span class="sr-only">محامي عقود</span>')
            t2 = t2.replace('assets/img/logo-horizontal-dark.svg',
                            'assets/img/logo-horizontal-light.svg')
            if t2 != t:
                open(p, 'w', encoding='utf-8').write(t2)
                changed += 1
    print('pages_fixed=%d' % changed)


if __name__ == '__main__':
    main()
