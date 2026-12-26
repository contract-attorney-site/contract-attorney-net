# -*- coding: utf-8 -*-
"""زر واتس دائري كبير ثابت أسفل ركن الصفحة — واستبدال الأيقونة الصغيرة في الهيدر"""
import os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = """
/* WA-FAB 2026-12-26: زر واتس دائري كبير ثابت أسفل ركن الصفحة (أمر المالك) */
html body .wafloat{display:flex!important;position:fixed!important;top:auto!important;right:auto!important;
 inset:auto auto 16px 16px!important;left:16px!important;bottom:16px!important;width:64px!important;height:64px!important;
 min-width:64px!important;min-height:64px!important;border-radius:50%!important;background:#25D366!important;
 color:#fff!important;align-items:center!important;justify-content:center!important;z-index:2147483000!important;
 box-shadow:0 6px 20px rgba(0,0,0,.30)!important;border:0!important;opacity:1!important;pointer-events:auto!important;
 transform:none!important;padding:0!important;line-height:1!important}
html body .wafloat svg{width:34px!important;height:34px!important;fill:#fff!important;color:#fff!important}
html body .wafloat span{display:none!important}
html body .wafloat:hover,html body .wafloat:focus-visible{background:#1EBE5D!important;transform:none!important}
@media (max-width:640px){html body .wafloat{width:60px!important;height:60px!important;min-width:60px!important;
 min-height:60px!important;left:14px!important;bottom:18px!important}}
"""
for rel in ['assets/mobile-fixes-v2.css', 'style.css', 'assets/css/style.css']:
    p = os.path.join(ROOT, rel)
    if os.path.exists(p):
        c = open(p, encoding='utf-8').read()
        if 'WA-FAB 2026-12-26' not in c:
            open(p, 'w', encoding='utf-8').write(c + CSS); print('css ->', rel)

ANCHOR = ('<a class="wafloat" href="https://wa.me/201094475294" aria-label="تواصل واتساب" title="تواصل واتساب">'
          '<svg viewBox="0 0 32 32" aria-hidden="true" focusable="false"><path d="M16 2.7C8.7 2.7 2.8 8.6 2.8 15.9c0 2.6.8 5 2.1 7L3 29.3l6.6-1.9c1.9 1.2 4.1 1.8 6.4 1.8 7.3 0 13.2-5.9 13.2-13.2S23.3 2.7 16 2.7zm0 24.1c-2.1 0-4.1-.6-5.8-1.6l-.4-.3-3.9 1.1 1.1-3.8-.3-.4a11 11 0 0 1-1.7-5.9C5 9.5 9.9 4.6 16 4.6c2.9 0 5.7 1.1 7.7 3.2a10.8 10.8 0 0 1 3.2 7.7c0 6.1-4.9 11-10.9 11zm5.5-8.2c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-.9 1.2-.3.2-.6 0a9 9 0 0 1-2.6-1.6 9.9 9.9 0 0 1-1.8-2.3c-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.3.3-.5s0-.4 0-.6-.7-1.7-1-2.3c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.1 1.1-1.1 2.6s1.1 3 1.3 3.2c.2.2 2.2 3.4 5.4 4.8.8.3 1.4.5 1.8.6.8.2 1.5.2 2 .1.6-.1 1.9-.8 2.2-1.5.3-.8.3-1.4.2-1.5-.1-.2-.3-.2-.6-.4z"/></svg></a>')
n_add = n_rm = 0
for f in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    if '/.git/' in f:
        continue
    s = open(f, encoding='utf-8').read(); o = s
    # شيل أيقونة الهيدر الصغيرة
    s = re.sub(r'<a\b[^>]*class="[^"]*(?:btn-whatsapp-icon|wa-head)[^"]*"[^>]*>.*?</a>', '', s, flags=re.S)
    if 'class="wafloat"' not in s:
        s = s.replace('</body>', ANCHOR + '\n</body>', 1); n_add += 1
    if s != o:
        open(f, 'w', encoding='utf-8').write(s); n_rm += 1
print('pages touched:', n_rm, '| fab added:', n_add)
