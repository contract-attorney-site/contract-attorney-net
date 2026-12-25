#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""توحيد لوحة الموقع على لون واحد — من مكان واحد.

الاستخدام:
    python3 tools/theme_unify.py --navy '#12263A' --navy-soft '#1B3350' --gold '#B08D57' --gold-text '#8A6A32'

بيعدّل: كل ملفات CSS اللي فيها متغيرات اللون + المتغيرات المكتوبة inline في صفحات HTML،
ويضيف رابط theme-palette.css لأي صفحة مش محمّلاه، ويكسر كاش style.css.
"""
import argparse, os, re, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS_FILES = ['style.css', 'assets/css/style.css', 'assets/css/style-blue.css',
             'assets/mobile-fixes-v2.css', 'assets/theme-palette.css',
             'store-assets/style.css', 'store-assets/home-ds.css']
# العائلة القديمة (أخضر) — تُستبدل كلها بالقيم الجديدة
OLD = {'navy': ['#0B2E26', '#0F5D4E', '#146B58', '#0B4A3E'],
       'gold': ['#B4653F', '#E3C9B4'],
       'text': ['#17231D', '#1A241F']}

def sub_vars(text, mapping):
    n = 0
    for key, val in mapping.items():
        pat = re.compile(r'(--%s\s*:\s*)(#[0-9A-Fa-f]{6})' % re.escape(key))
        def rep(m):
            nonlocal n
            if m.group(2).upper() != val.upper():
                n += 1
                return m.group(1) + val
            return m.group(0)
        text = pat.sub(rep, text)
    return text, n

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--navy', required=True)
    ap.add_argument('--navy-soft', default=None)
    ap.add_argument('--gold', default=None)
    ap.add_argument('--gold-text', default=None)
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()

    mapping = {'navy': a.navy}
    if a.navy_soft: mapping['navy-soft'] = a.navy_soft
    if a.gold: mapping['gold'] = a.gold
    if a.gold_text: mapping['gold-text'] = a.gold_text

    total = 0
    for rel in CSS_FILES:
        p = os.path.join(ROOT, rel)
        if not os.path.exists(p):
            continue
        s = open(p, encoding='utf-8').read(); o = s
        s, n = sub_vars(s, mapping)
        # القيم القديمة الصريحة (hex) في نفس الملفات
        if a.navy:
            for old in OLD['navy']:
                s = re.sub(old, a.navy, s, flags=re.I)
        if a.gold:
            for old in OLD['gold']:
                s = re.sub(old, a.gold, s, flags=re.I)
        if s != o:
            total += n
            print('%-34s %d متغير' % (rel, n))
            if not a.dry_run:
                open(p, 'w', encoding='utf-8').write(s)

    pages = 0
    for p in glob.glob(ROOT + '/**/*.html', recursive=True):
        rel = os.path.relpath(p, ROOT)
        if rel.startswith('assets/') or rel.startswith('.git'):
            continue
        s = open(p, encoding='utf-8').read(); o = s
        s, n = sub_vars(s, mapping)
        total += n
        if a.navy:
            for old in OLD['navy']:
                s = re.sub(old, a.navy, s, flags=re.I)
        # صفحات مش محمّلة الثيم
        if 'theme-palette.css' not in s and '</head>' in s:
            s = s.replace('</head>', '<link rel="stylesheet" href="/assets/theme-palette.css?v=20261225t">\n</head>', 1)
        s = re.sub(r'(theme-palette\.css)\?v=[0-9a-z]+', r'\1?v=20261225t', s)
        if s != o:
            pages += 1
            if not a.dry_run:
                open(p, 'w', encoding='utf-8').write(s)
    print('CSS vars changed: %d | pages touched: %d%s' % (total, pages, ' (dry-run)' if a.dry_run else ''))

if __name__ == '__main__':
    main()
