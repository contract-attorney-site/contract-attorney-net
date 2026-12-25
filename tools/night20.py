# -*- coding: utf-8 -*-
"""المدونة بتصنيفاتها: تجميع مقالات /articles/index.html تحت تصنيفات + فهرس قفز."""
import os, re, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'articles', 'index.html')
s = open(P, encoding='utf-8').read()
if 'ac-cats' in s:
    print('already categorised'); raise SystemExit
m = re.search(r'<ul>(.*?)</ul>', s, flags=re.S)
if not m:
    print('no list found'); raise SystemExit
items = re.findall(r'<li><a href="([^"]+\.html)">(.*?)</a></li>', m.group(1), flags=re.S)
print('articles:', len(items))
# ضم المقالات اللي مش متوصلة من الفهرس
import glob as _g
linked = {h for h, _ in items}
extra = []
for f in sorted(_g.glob(os.path.join(ROOT, 'articles', '*.html'))):
    fn = os.path.basename(f)
    if fn == 'index.html' or fn in linked:
        continue
    src = open(f, encoding='utf-8').read()
    t = re.search(r'<h1[^>]*>(.*?)</h1>', src, flags=re.S)
    title = html.unescape(re.sub(r'<[^>]+>', '', t.group(1))).strip() if t else fn.replace('.html', '')
    extra.append((fn, title))
items += extra
print('added unlinked:', len(extra))

CATS = [
    ('عمل وتوظيف', r'عمل|موظف|أجر|توظيف|استقالة|مكافأة|إجاز|ساعات|فصل|إنهاء الخدمة|عمال|عاملاً'),
    ('عقارات وإيجار', r'إيجار|إيجاري|سكني|تجاري.*إيجار|عقار|ملكية|بيع.*عقار|رهن|إيجار.*سكني|إيجار.*تجاري|حيازة|أجرة'),
    ('مقاولات وهندسة', r'مقاول|إنشاء|هندس|إشراف|تصميم.*معمار|بناء|ترميم|مشروع.*تنفيذ|توريد.*مواد'),
    ('تجارة وبيع وتوزيع', r'بيع|شراء|توزيع|توريد|وكالة|امتياز|وساطة|تجاري|بضاعة|تصدير|استيراد|سمسرة'),
    ('شراكة وشركات', r'شراكة|مساهم|حصص|مذكرة تفاهم|اندماج|استحواذ|تأسيس|شركة|مؤسس|مستثمر|تمويل'),
    ('تقنية وملكية فكرية', r'برمج|موقع|تطبيق|كود|تصميم|ملكية فكرية|علامة تجارية|حقوق.*مؤلف|بيانات|استضافة|صيانة'),
    ('خدمات واستشارات', r'خدمات|استشار|تسويق|إعلان|حملة|محتوى|وكالة.*تسويق|دعم|صيانة|تشغيل|إدارة'),
    ('مراجعة وصياغة العقود', r'مراجع|صياغ|بند|بنود|توقيع|تعديل|نسختين|ترجمة|إثبات|تحكيم|نزاع|تعويض|شرط جزائي|سرية|عدم منافسة'),
]
buckets = {name: [] for name, _ in CATS}
buckets['موضوعات أخرى'] = []
for href, text in items:
    t = html.unescape(re.sub(r'<[^>]+>', '', text))
    placed = False
    for name, pat in CATS:
        if re.search(pat, t):
            buckets[name].append((href, text)); placed = True; break
    if not placed:
        buckets['موضوعات أخرى'].append((href, text))
for k, v in buckets.items():
    print(k, len(v))

titles = {'عمل وتوظيف': 'عقود العمل والتوظيف', 'عقارات وإيجار': 'العقارات والإيجار',
          'مقاولات وهندسة': 'المقاولات والهندسة', 'تجارة وبيع وتوزيع': 'التجارة والبيع والتوزيع',
          'شراكة وشركات': 'الشراكة والشركات', 'تقنية وملكية فكرية': 'التقنية والملكية الفكرية',
          'خدمات واستشارات': 'الخدمات والاستشارات', 'مراجعة وصياغة العقود': 'المراجعة والصياغة',
          'موضوعات أخرى': 'موضوعات أخرى'}
nav, blocks = [], []
for name, _, in [(n, p) for n, p in CATS] + [('موضوعات أخرى', '')]:
    lst = buckets[name]
    if not lst:
        continue
    slug = 'cat-%d' % (len(blocks) + 1)
    nav.append('<a href="#%s">%s <span>%d</span></a>' % (slug, titles[name], len(lst)))
    lis = ''.join('<li><a href="%s">%s</a></li>' % (h, t) for h, t in lst)
    blocks.append('<section class="ac-cat" id="%s"><h2>%s <span class="ac-cat-n">%d مقال</span></h2><ul>%s</ul></section>'
                  % (slug, titles[name], len(lst), lis))
NEW = ('<nav class="ac-cats" aria-label="تصنيفات المقالات"><strong>تصنيفات المقالات</strong><div class="ac-cats-list">%s</div></nav>\n%s'
       % ('<span class="ac-sep">·</span>'.join(nav), '\n'.join(blocks)))
s = s[:m.start()] + NEW + s[m.end():]
CSS = '''
/* ac-cats 2026-12-25: تصنيفات المدونة */
.ac-cats{background:#F6F2EA;border:1px solid rgba(18,38,58,.1);border-radius:14px;padding:14px 16px;margin:18px 0 26px}
.ac-cats strong{display:block;margin-bottom:8px;color:#12263A;font-size:15px}
.ac-cats-list{display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center}
.ac-cats-list a{color:#1F4E79;text-decoration:none;font-size:14.5px;font-weight:600}
.ac-cats-list a span{color:#B08D57}
.ac-cats-list a:hover{text-decoration:underline}
.ac-cat{margin:0 0 26px}
.ac-cat h2{font-size:21px;margin:0 0 10px;color:#12263A}
.ac-cat-n{font-size:14px;color:#B08D57;font-weight:600}
.ac-cat ul{padding-inline-start:20px;margin:0}
.ac-cat li{margin:0 0 8px;line-height:1.8}
'''
CSSP = os.path.join(ROOT, 'assets', 'css', 'style.css')
c = open(CSSP, encoding='utf-8').read()
if 'ac-cats 2026-12-25' not in c:
    open(CSSP, 'w', encoding='utf-8').write(c.rstrip() + CSS)
open(P, 'w', encoding='utf-8').write(s)
print('categorised sections=%d' % len(blocks))
