# -*- coding: utf-8 -*-
"""ترقية ٢٥ ديسمبر: عناوين أكبر، اسم البراند ذهبي مقروء، زر واتساب دائري رسمي."""
import os, re, io

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = os.path.join(ROOT, 'assets', 'css', 'style.css')

BLOCK = """
/* ===== refresh 2026-12-25: type scale + brand contrast + whatsapp button ===== */
:root{--ac-gold:#B08D57;--ac-gold-lt:#D9B87C;--ac-navy:#12263A;--ac-cream:#F6F2EA}
body{--ac-h1:34px;--ac-h2:26px;--ac-h3:21px}
h1{font-size:var(--ac-h1)!important;line-height:1.28!important;letter-spacing:-.2px}
h2{font-size:var(--ac-h2)!important;line-height:1.3!important}
h3{font-size:var(--ac-h3)!important;line-height:1.35!important}
@media (min-width:900px){body{--ac-h1:46px;--ac-h2:34px;--ac-h3:24px}}
@media (max-width:559px){body{--ac-h1:31px;--ac-h2:24px;--ac-h3:20px}}
.site-header .brand{color:var(--ac-gold-lt)!important;font-weight:800}
.site-header .brand img{height:38px!important;width:auto!important}
.site-header .brand-name{color:var(--ac-gold-lt);font-weight:800;font-size:20px;line-height:1.2;white-space:nowrap}
.site-header .site-nav a{color:#F6F2EA!important}
.site-header .site-nav a:hover,.site-header .site-nav a:focus{color:var(--ac-gold-lt)!important}
.site-footer{color:#E7EDF3}
.site-footer a{color:#F6F2EA}
.kg-wa{width:60px!important;height:60px!important;padding:0!important;border-radius:50%!important;
  justify-content:center!important;background:#25D366!important;color:#fff!important;
  bottom:calc(16px + env(safe-area-inset-bottom,0px))!important;inset-inline-end:16px!important;
  box-shadow:0 8px 22px rgba(0,0,0,.28)!important;transition:transform .15s ease,box-shadow .15s ease}
.kg-wa svg{width:30px!important;height:30px!important;fill:#fff!important;color:#fff!important}
.kg-wa span{position:absolute!important;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;
  clip:rect(0,0,0,0);white-space:nowrap;border:0}
.kg-wa:hover,.kg-wa:focus-visible{transform:scale(1.06);box-shadow:0 10px 26px rgba(0,0,0,.34)}
.kg-wa:active{transform:scale(.97)}
@media (max-width:559px){.kg-wa{width:56px!important;height:56px!important}.kg-wa svg{width:28px!important;height:28px!important}}
"""

MARK = 'refresh 2026-12-25'


def main():
    s = open(CSS, encoding='utf-8').read()
    if MARK in s:
        print('css already updated')
    else:
        s = s.rstrip() + '\n' + BLOCK
        open(CSS, 'w', encoding='utf-8').write(s)
        print('css updated')

    # brand name visible in header (gold) across all pages
    changed = 0
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [d for d in dn if d not in ('.git', 'node_modules', 'assets')]
        for f in fn:
            if not f.endswith('.html'):
                continue
            p = os.path.join(dp, f)
            t = open(p, encoding='utf-8', errors='replace').read()
            if 'brand-name' in t or 'class="brand"' not in t:
                continue
            t2 = t.replace('<span class="sr-only">محامي عقود</span>',
                           '<span class="brand-name">محامي عقود</span>', 1)
            if t2 != t:
                open(p, 'w', encoding='utf-8').write(t2)
                changed += 1
    print('pages_brand=%d' % changed)


if __name__ == '__main__':
    main()
