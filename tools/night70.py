# -*- coding: utf-8 -*-
"""إصلاح بقايا الحذف: كلمات الهيدر المعلّقة + CSS زر واتس على الرئيسية + كسر كاش الملفات"""
import os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSSFAB = """
/* WA-FAB 2026-12-26: زر واتس دائري كبير ثابت أسفل ركن الصفحة */
html body .wafloat{display:flex!important;position:fixed!important;top:auto!important;right:auto!important;
 left:16px!important;bottom:16px!important;width:64px!important;height:64px!important;min-width:64px!important;
 min-height:64px!important;border-radius:50%!important;background:#25D366!important;color:#fff!important;
 align-items:center!important;justify-content:center!important;z-index:2147483000!important;
 box-shadow:0 6px 20px rgba(0,0,0,.30)!important;border:0!important;opacity:1!important;pointer-events:auto!important;
 transform:none!important;padding:0!important;line-height:1!important;overflow:hidden!important}
html body .wafloat svg{width:34px!important;height:34px!important;fill:#fff!important;color:#fff!important}
html body .wafloat span{display:none!important}
html body .wafloat:hover,html body .wafloat:focus-visible{background:#1EBE5D!important}
@media (max-width:640px){html body .wafloat{width:60px!important;height:60px!important;min-width:60px!important;
 min-height:60px!important;left:14px!important;bottom:18px!important}}
"""
n_nav = n_css = 0
for f in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    if '/.git/' in f:
        continue
    s = open(f, encoding='utf-8').read(); o = s
    # ١) كلمات معلّقة جوه الهيدر/الفوتر بعد حذف الأنكور
    def clean_nav(m):
        blk = m.group(0)
        for w in ('الشرح', 'البنود', 'المكتبة'):
            blk = re.sub(r'(?<=>)%s(?=<)|(?<=">)%s(?=<)' % (w, w), '', blk)
            blk = re.sub(r'>\s*%s\s*<' % w, '><', blk)
        return blk
    s2 = re.sub(r'<nav\b[^>]*>.*?</nav>', clean_nav, s, flags=re.S)
    s2 = re.sub(r'<ul>\s*(?:<li>\s*<a[^>]*>[^<]*</a>\s*</li>\s*)+</ul>',
                lambda m: re.sub(r'(?<=</a>)\s*(الشرح|البنود|المكتبة)\s*(?=<)', '', m.group(0)), s2)
    if s2 != s:
        s = s2; n_nav += 1
    # ٢) CSS الزر داخل <style> الصفحة (يضمن ظهوره حتى لو الملف الخارجي متأخر)
    if 'class="wafloat"' in s and 'WA-FAB 2026-12-26' not in s:
        i = s.rfind('</style>')
        if i > 0:
            s = s[:i] + CSSFAB + s[i:]; n_css += 1
    # ٣) كسر كاش
    s = re.sub(r'(style\.css\?v=)[0-9a-z]+', r'\g<1>20261226d', s)
    s = re.sub(r'(mobile-fixes-v2\.css\?v=)[0-9a-z]+', r'\g<1>20261226d', s)
    if s != o:
        open(f, 'w', encoding='utf-8').write(s)
print('nav cleaned:', n_nav, '| css injected:', n_css)
