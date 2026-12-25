# -*- coding: utf-8 -*-
"""(١) تصحيح روابط الفوتر. (٢) تصنيفات المدونة في الرئيسية. (٣) توصيل كروت المدونة بمقالاتها."""
import os, re, glob, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TEXTFIX = [('سياسة الخصوصية', '/privacy.html'), ('الشروط والأحكام', '/terms.html'),
           ('من نحن', '/about.html'), ('كيف يعمل الموقع', '/#how-it-works'),
           ('جميع المقالات', '/articles/')]

changed = 0
for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    rel = os.path.relpath(p, ROOT)
    if rel.startswith(('en/', 'de/', 'assets/', '.git')):
        continue
    s = open(p, encoding='utf-8').read(); o = s
    fi = s.find('<footer')
    if fi < 0:
        continue
    head, foot = s[:fi], s[fi:]
    ids = set(re.findall(r'id="([^"]+)"', s))

    def fix_link(m):
        href, text = m.group(1), m.group(2)
        plain = html.unescape(re.sub(r'<[^>]+>', '', text)).strip()
        for label, target in TEXTFIX:
            if label in plain:
                return m.group(0).replace('href="%s"' % href, 'href="%s"' % target)
        if href.startswith('#') and len(href) > 1:
            anchor = href[1:]
            if rel != 'index.html' and anchor not in ids:
                return m.group(0).replace('href="%s"' % href, 'href="/%s"' % href)
        return m.group(0)

    foot = re.sub(r'<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', fix_link, foot, flags=re.S)
    s = head + foot
    if s != o:
        open(p, 'w', encoding='utf-8').write(s); changed += 1
print('footer pages fixed:', changed)

# ---------- الرئيسية: كروت المدونة + التصنيفات ----------
p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read(); o = s
CARDS = ['/legal/a-non-compete-clause-employment/', '/legal/t-mou/', '/clauses/ip-assignment.html']
i = s.find('id="blog"')
if i > 0:
    seg = s[i:i + 9000]
    # كروت المدونة: أول ٣ روابط href="#blog" جوّه القسم
    cnt = [0]
    def card(m):
        if cnt[0] < 3:
            u = CARDS[cnt[0]]; cnt[0] += 1
            return m.group(0).replace('href="#blog"', 'href="%s"' % u)
        return m.group(0)
    newseg = re.sub(r'<a[^>]*href="#blog"[^>]*>', card, seg)
    s = s[:i] + newseg + s[i + 9000:]
    print('blog cards relinked:', cnt[0])

CATS = [('عقود العمل والتوظيف', 1), ('العقارات والإيجار', 2), ('المقاولات والهندسة', 3),
        ('التجارة والبيع والتوزيع', 4), ('الشراكة والشركات', 5), ('التقنية والملكية الفكرية', 6),
        ('الخدمات والاستشارات', 7), ('المراجعة والصياغة', 8), ('موضوعات أخرى', 9)]
if 'blog-cats' not in s:
    chip = ('<a href="/articles/#cat-%d" style="display:inline-block;padding:7px 14px;border-radius:50px;'
            'background:var(--gold-light);color:#7A5C2E;border:1px solid rgba(176,141,87,.4);'
            'font-size:.85rem;font-weight:600;text-decoration:none">%s</a>')
    row = ('\n        <div class="blog-cats" style="display:flex;flex-wrap:wrap;gap:8px;'
           'justify-content:center;margin:0 0 26px">\n          '
           + '\n          '.join(chip % (n, t) for t, n in CATS) + '\n        </div>\n')
    s = s.replace('<div class="blog-grid">', row + '        <div class="blog-grid">', 1)
    print('category chips added:', 'blog-cats' in s)
if s != o:
    open(p, 'w', encoding='utf-8').write(s)
