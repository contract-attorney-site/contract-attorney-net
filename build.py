#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Static site builder for the contract services site (Arabic, RTL).

Renders every page from structured content, writes sitemap.xml and robots.txt,
then validates the output against the publishing checklist.
"""
import json
import os
import re
import shutil
import sys

import hashlib


def _v(rel):
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src", rel)
    try:
        return hashlib.md5(open(f, "rb").read()).hexdigest()[:8]
    except OSError:
        return "1"


ASSET_V_CSS = _v("assets/css/style.css")
ASSET_V_JS = _v("assets/js/main.js")

BASE_URL = os.environ.get("SITE_BASE", "https://contract-attorney-site.github.io/contract-attorney-net/").rstrip("/") + "/"
BRAND = "محامي عقود"
SITE_NAME = "محامي عقود"
WA = "https://wa.me/201094475294"


ART_ALT = {
    "drafting-commercial-contracts": "وثيقة عقد تجاري بقلم وختم",
    "services-contracts": "جدول مخرجات خدمة مع بنودها",
    "contract-review": "عقد مفتوح بجانبه قائمة ملاحظات",
    "legal-consultation": "ميزان العدالة بجانب ملف استشارة",
    "employment-contracts": "عقد عمل بجانبه ملف موظف",
    "nda": "مغلف مختوم يحمل وثيقة سرية",
    "mou": "مذكرة تفاهم موقّعة بجانب عقد",
    "supply-contracts": "شحنة وصناديق مع كشف استلام",
    "maintenance-contracts": "تقرير زيارة صيانة مع قائمة أصول",
    "management-contracts": "لوحة صلاحيات وتقارير إدارية",
    "marketing-contracts": "تقرير حملة مع مخطط نتائج",
    "social-media-management": "تقويم محتوى بجانب حساب تواصل",
    "brokerage-contracts": "ملف صفقة وسجل مشترين",
    "cooperation-agreement": "وثيقة تعاون بين شركتين",
    "websites-apps-contracts": "واجهة موقع بجانب صفحة شروط",
    "website-programming-contract": "خطة مراحل مشروع برمجي",
    "legal-correspondence": "خطاب رسمي مع إيصال تبليغ",
}
DEFAULT_ART_ALT = "وثيقة عقد بقلم وختم"

import json as _json
LAST_UPDATED = {}
try:
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "content", "last_updated.json"), encoding="utf-8") as _f:
        LAST_UPDATED = _json.load(_f)
except Exception:
    LAST_UPDATED = {}

AR_MONTHS = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو",
             "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]


def ar_date(iso):
    y, m, d = iso.split("-")
    return "%d %s %s" % (int(d), AR_MONTHS[int(m) - 1], y)


AR_NUM_WORD = {3: "ثلاثة", 4: "أربعة", 5: "خمسة", 6: "ستة", 7: "سبعة",
               8: "ثمانية", 9: "تسعة", 10: "عشرة", 11: "أحد عشر", 12: "اثنا عشر"}
_NUM_RE = re.compile(r"(ب?)(ثلاثة|أربعة|خمسة|ستة|سبعة|ثمانية|تسعة|عشرة|أحد عشر|اثنا عشر)")


def _with_tail(slug, ans):
    tail = ANSWER_TAIL.get(slug)
    return (ans + " " + tail).strip() if tail else ans


def count_items(ans):
    if ":" not in ans:
        return 0
    tail = ans.split(":", 1)[1]
    tail = tail.split(". ", 1)[0]
    return len([x for x in tail.split("،") if x.strip()])


def gen_answer(ans, n_sections):
    """يولّد رقم الصندوق من عدد بنوده المسرودة، ويرفض البناء إذا خالف عدد الأقسام."""
    items = count_items(ans)
    if not items:
        return ans
    m = _NUM_RE.search(ans)
    if m:
        word = AR_NUM_WORD.get(items)
        if not word:
            raise SystemExit("answer-number: unsupported item count %d" % items)
        ans = ans[:m.start()] + m.group(1) + word + ans[m.end():]
    if m and items != n_sections:
        raise SystemExit("answer-sections-mismatch: %d items vs %d sections" % (items, n_sections))
    return ans


def updated_html(path):
    iso = LAST_UPDATED.get(path)
    if not iso:
        import datetime as _dt
        iso = _dt.datetime.utcnow().strftime("%Y-%m-%d")
    return ('<p class="updated">آخر تحديث: <time datetime="%s">%s</time></p>' % (iso, ar_date(iso)))


def review_html(slug):
    pair = SERVICE_REVIEW.get(slug)
    if not pair:
        return ""
    out = ['<div class="review-strip" aria-label="رأي عميل">']
    for i in pair:
        if i is None:
            continue
        r = REVIEWS[i]
        out.append('<blockquote class="rev"><p>%s</p><footer>%s — %s</footer></blockquote>' % (r["quote"], r["src"], r["label"]))
    out.append("</div>")
    return "\n      ".join(out)


def wa_quote(text):
    from urllib.parse import quote as _q
    return WA + "?text=" + _q(text, safe="")
WA_ICON = '<svg class="wa-ico" viewBox="0 0 24 24" width="26" height="26" aria-hidden="true" focusable="false"><path fill="#ffffff" d="M12 2.2A9.8 9.8 0 0 0 3.6 17l-1.3 4.6 4.7-1.3A9.8 9.8 0 1 0 12 2.2zm0 1.9a7.9 7.9 0 1 1-4 14.7l-.3-.2-2.7.7.7-2.6-.2-.3A7.9 7.9 0 0 1 12 4.1z"/><path fill="#ffffff" d="M9.1 7.6c.2 0 .4 0 .5.3l.9 2c.1.2 0 .4-.1.6l-.5.6c-.1.1-.2.3 0 .6.4.7 1 1.3 1.7 1.8.6.4 1.1.6 1.4.7.2.1.4 0 .5-.1l.6-.7c.2-.2.3-.2.5-.1l2 .9c.2.1.3.2.3.4 0 .6-.2 1.4-.7 1.8-.4.4-1 .7-1.7.6-1.2-.1-2.7-.8-4-2-1.3-1.2-2.2-2.6-2.4-3.7-.1-.7.1-1.4.5-1.9.2-.3.6-.5.9-.5z"/></svg>'
OUT = os.environ.get("SITE_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")

from content.services_a import SERVICES_A
from content.services_b import SERVICES_B
from content.services_c import SERVICES_C
from content.services_d import SERVICES_D
from content.services_e import SERVICES_E
from content.extra_sections import EXTRA_SECTIONS
from content.expand_articles import EXPAND
from content.reviews import REVIEWS, SERVICE_REVIEW, RATING_BADGE
from content.article_overrides import OVERRIDES
from content.answers import ANSWER_FIX
from content.answer_tail import ANSWER_TAIL
for _k, _v in EXPAND.items():
    EXTRA_SECTIONS.setdefault(_k, []).extend(_v)
from content.pages import HOME, SERVICES_HUB, ABOUT, CONTACT, PRIVACY, SAMPLES, SERVICE_CARDS

SERVICES = SERVICES_A + SERVICES_B + SERVICES_C + SERVICES_D + SERVICES_E
from content.extras import EXTRAS
from content.sub_articles import SUB_ARTICLES

for _s in SERVICES:
    if _s["slug"] in EXTRAS:
        _s.update(EXTRAS[_s["slug"]])

SERVICE_BY_SLUG = {s["slug"]: s for s in SERVICES}


# ---------------------------------------------------------------- helpers
def esc(t):
    return (t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


def url_for(path):
    return BASE_URL + path.lstrip("/")


def paragraphs(items):
    out = []
    for p in items:
        out.append("<p>%s</p>" % p)
    return "\n      ".join(out)


def bullets(items, cls=""):
    li = "\n        ".join("<li>%s</li>" % i for i in items)
    c = ' class="%s"' % cls if cls else ""
    return "<ul%s>\n        %s\n      </ul>" % (c, li)


def table(t):
    head = "".join("<th scope=\"col\">%s</th>" % h for h in t["cols"])
    rows = []
    for r in t["rows"]:
        cells = []
        for i, c in enumerate(r):
            if i == 0:
                cells.append("<th scope=\"row\">%s</th>" % c)
            else:
                label = t["cols"][i] if i < len(t["cols"]) else ""
                cells.append('<td data-label="%s">%s</td>' % (label, c))
        rows.append("<tr>%s</tr>" % "".join(cells))
    return ('<div class="table-wrap">\n        <table>\n          <caption>%s</caption>\n'
            '          <thead><tr>%s</tr></thead>\n          <tbody>\n            %s\n          </tbody>\n'
            '        </table>\n      </div>') % (t["title"], head, "\n            ".join(rows))


def jsonld_common(page_url, crumbs):
    graph = [
        {
            "@type": "Organization",
            "@id": url_for("#organization"),
            "name": BRAND,
            "url": BASE_URL,
            "logo": {"@type": "ImageObject", "url": url_for("assets/img/logo.svg")},
            "description": "فريق متخصص في صياغة ومراجعة العقود والاتفاقيات للشركات والأفراد عن بُعد.",
            "areaServed": ["SA", "AE", "KW", "QA", "EG", "AR"],
            "knowsLanguage": ["ar"],
            "contactPoint": [{
                "@type": "ContactPoint",
                "contactType": "customer support",
                "availableLanguage": ["ar"],
                "url": WA,
            }],
        },
        {
            "@type": "WebSite",
            "@id": url_for("#website"),
            "url": BASE_URL,
            "name": SITE_NAME,
            "inLanguage": "ar",
            "publisher": {"@id": url_for("#organization")},
        },
        {
            "@type": "LegalService",
            "@id": url_for("#legalservice"),
            "name": SITE_NAME,
            "url": BASE_URL,
            "description": "صياغة ومراجعة العقود والاتفاقيات والمخاطبات القانونية للشركات والأفراد عن بُعد.",
            "provider": {"@id": url_for("#organization")},
            "areaServed": ["SA", "AE", "KW", "QA", "EG", "AR"],
            "serviceType": "Contract drafting and review",
            "availableChannel": {
                "@type": "ServiceChannel",
                "serviceUrl": WA,
                "availableLanguage": "ar",
            },
        },
    ]
    if crumbs:
        items = []
        for i, (name, path) in enumerate(crumbs, start=1):
            items.append({
                "@type": "ListItem",
                "position": i,
                "name": name,
                "item": (url_for(path) if path else BASE_URL),
            })
        graph.append({
            "@type": "BreadcrumbList",
            "@id": page_url + "#breadcrumb",
            "itemListElement": items,
        })
    return {"@context": "https://schema.org", "@graph": graph}


def jsonld_faq(faqs):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a},
        } for q, a in faqs],
    }


def crumbs_html(crumbs):
    parts = []
    for i, (name, path) in enumerate(crumbs):
        last = i == len(crumbs) - 1
        if last or not path:
            parts.append('<li aria-current="page">%s</li>' % name)
        else:
            parts.append('<li><a href="%s">%s</a></li>' % (url_for(path), name))
    return ('<nav class="crumbs" aria-label="مسار التنقل">\n      <ol>\n        %s\n      </ol>\n    </nav>'
            % "\n        ".join(parts))


ARTICLES_BLOCK = '''    <section>
      <h2>مقالات تفصيلية في هذه الخدمة</h2>
      <ul class="related">
      %s
      </ul>
    </section>'''

PREP_BLOCK = '''    <section>
      <h2>15. ما تحتاجه للبدء في %s</h2>
      <p>%s</p>
      %s
    </section>'''

HEADER = """<a class="skip" href="#main">انتقل إلى المحتوى</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{home}">
      <img src="{logo}" alt="شعار {brand}" width="40" height="40" loading="eager" decoding="async">
      <span>{brand}</span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">القائمة</button>
    <nav id="site-nav" class="site-nav" aria-label="التنقل الرئيسي">
      <a href="{home}">الرئيسية</a>
      <a href="{services}">الخدمات</a>
      <a href="{samples}">النماذج</a>
      <a href="{faq}">الأسئلة</a>
      <a href="{about}">من نحن</a>
      <a href="{contact}">تواصل</a>
    </nav>
  </div>
</header>"""

FOOTER = """<footer class="site-footer">
  <div class="wrap">
    <div class="foot-col">
      <p class="foot-brand">{brand}</p>
      <p>صياغة ومراجعة العقود والاتفاقيات والمخاطبات القانونية للشركات والأفراد عن بُعد.</p>
      <p class="note">الخدمة صياغة ومراجعة واستشارة تعاقدية، ولا تشمل الترافع أمام المحاكم.</p>
    </div>
    <div class="foot-col">
      <p class="foot-title">روابط</p>
      <ul>
        <li><a href="{services}">الخدمات</a></li>
        <li><a href="{samples}">النماذج</a></li>
        <li><a href="{about}">من نحن</a></li>
        <li><a href="{contact}">تواصل</a></li>
        <li><a href="{privacy}">سياسة الخصوصية</a></li>
      </ul>
    </div>
    <div class="foot-col">
      <p class="foot-title">تواصل</p>
      <a class="wa-btn" href="{wa}" rel="noopener" aria-label="تواصل عبر واتساب">
        <svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2 22l5.25-1.38a9.9 9.9 0 0 0 4.79 1.22h.01c5.46 0 9.91-4.45 9.91-9.91S17.5 2 12.04 2zm0 18.02h-.01a8.2 8.2 0 0 1-4.19-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.19 8.19 0 0 1-1.26-4.35c0-4.54 3.7-8.23 8.25-8.23 2.2 0 4.27.86 5.83 2.42a8.18 8.18 0 0 1 2.41 5.82c0 4.54-3.7 8.2-8.24 8.2zm4.52-6.16c-.25-.12-1.47-.72-1.69-.81-.23-.08-.39-.12-.56.13-.16.25-.64.81-.79.97-.14.17-.29.19-.54.06-.25-.12-1.06-.39-2.02-1.25-.75-.66-1.25-1.48-1.4-1.73-.14-.25-.01-.39.11-.51.11-.11.25-.29.37-.44.12-.14.16-.25.25-.41.08-.17.04-.31-.02-.44-.06-.12-.56-1.35-.77-1.85-.2-.48-.41-.42-.56-.43h-.48c-.17 0-.44.06-.66.31-.23.25-.87.85-.87 2.07 0 1.22.89 2.4 1.01 2.56.12.17 1.75 2.67 4.23 3.74.59.26 1.05.41 1.41.52.59.19 1.13.16 1.56.1.48-.07 1.47-.6 1.68-1.18.21-.58.21-1.07.14-1.18-.06-.11-.23-.17-.48-.29z"/></svg>
        <span>واتساب</span>
      </a>
    </div>
  </div>
  <div class="wrap foot-bottom">
    <p>© <span id="year">2026</span> {brand}. جميع الحقوق محفوظة.</p>
  </div>
</footer>"""


def render(page):
    path = page["path"]
    page_url = url_for("" if path == "index.html" else path)
    ld = [jsonld_common(page_url, page.get("crumbs"))]
    if page.get("faqs"):
        ld.append(jsonld_faq(page["faqs"]))
    ld_html = "\n  ".join(
        '<script type="application/ld+json">%s</script>'
        % json.dumps(x, ensure_ascii=False, separators=(",", ":")) for x in ld)

    EN_MIRROR = set([
        "index.html", "services.html", "samples.html", "about.html", "contact.html", "privacy.html",
    ] + ["services/%s.html" % s["slug"] for s in SERVICES])
    if path in EN_MIRROR:
        en_path = "" if path == "index.html" else path
        alts = ('<link rel="alternate" hreflang="ar" href="%s">\n  '
                '<link rel="alternate" hreflang="en" href="%sen/%s">\n  '
                '<link rel="alternate" hreflang="x-default" href="%s">'
                % (page_url, BASE_URL, en_path, page_url))
    else:
        alts = '<link rel="alternate" hreflang="ar" href="%s">' % page_url

    head = """<!doctype html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{url}">
  {alts}
  <meta name="robots" content="index,follow,max-image-preview:large">
  <meta name="theme-color" content="#12263A">
  <meta property="og:type" content="{ogtype}">
  <meta property="og:site_name" content="{brand}">
  <meta property="og:locale" content="ar_AR">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{og}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{base}assets/img/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="{base}assets/img/apple-touch-icon.png">
  <link rel="preload" href="{base}assets/fonts/tajawal-arabic.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{base}assets/css/style.css?v={cssv}">
  {ld}
</head>
<body>""".format(title=esc(page["title"]), desc=esc(page["desc"]), url=page_url,
                   brand=BRAND, og=url_for("assets/img/og-cover.png"), base=BASE_URL,
                   cssv=ASSET_V_CSS, alts=alts, ogtype=page.get("og_type", "website"),
                   ld=ld_html)

    body = [
        HEADER.format(home=url_for(""), logo=url_for("assets/img/logo.svg"), brand=BRAND,
                      services=url_for("services.html"), about=url_for("about.html"), samples=url_for("samples.html"),
                      faq=url_for("faq.html"), contact=url_for("contact.html")),
        '<main id="main">',
    ]
    if page.get("crumbs"):
        body.append('  <div class="wrap">%s</div>' % crumbs_html(page["crumbs"]))
    art = page.get("art")
    if page.get("hero"):
        body.append('<section class="hero">')
        body.append('  <div class="wrap hero-grid">')
        body.append('    <div class="hero-copy">')
        body.append('      <h1>%s</h1>' % page["h1"])
        body.append('      <div class="answer">%s</div>' % page["answer_html"])
        body.append('      <div class="hero-btns">'
                    '<a class="btn btn-lg btn-wa" href="%s" rel="noopener">'
                    '%s<span>اطلب الخدمة عبر واتساب</span></a>'
                    '<a class="btn btn-lg btn-quote" href="%s" rel="noopener" target="_blank">اطلب عرض سعر</a></div>'
                    % (WA, WA_ICON, page.get("quote_link") or wa_quote("أريد عرض سعر لعقد")))
        body.append('    </div>')
        body.append('    <div class="hero-art"><img src="%sassets/img/art-hero.svg" '
                    'alt="ميزان العدالة بجانب وثيقة عقد وختم ذهبي" width="200" height="150" '
                    'fetchpriority="high" decoding="async"></div>' % BASE_URL)
        body.append('  </div>')
        body.append('  <div class="wrap"><ul class="trust">'
                    '<li><strong>+20</strong> سنة خبرة</li>'
                    '<li><strong>48</strong> ساعة تسليم</li>'
                    '<li>تعامل عن بُعد</li>'
                    '<li><strong>17</strong> خدمة تعاقدية</li></ul></div>')
        body.append('</section>')

        if page.get("badge"):
            body.append('  <div class="wrap">%s</div>' % page["badge"])
        if page.get("quote_link"):
            body.append('  <div class="wrap top-cta"><a class="btn btn-quote" href="%s" rel="noopener" target="_blank">اطلب عرض سعر عبر واتساب</a></div>' % page["quote_link"])
        body.append('  <article class="wrap page">')
    else:
        if page.get("badge"):
            body.append('  <div class="wrap">%s</div>' % page["badge"])
        if page.get("quote_link"):
            body.append('  <div class="wrap top-cta"><a class="btn btn-quote" href="%s" rel="noopener" target="_blank">اطلب عرض سعر عبر واتساب</a></div>' % page["quote_link"])
        body.append('  <article class="wrap page">')
        if art:
            body.append('    <div class="page-head"><div class="page-head-copy"><h1>%s</h1>'
                        '<div class="answer">%s</div></div>'
                        '<img class="page-art" src="%sassets/img/art-%s.svg" alt="رسم توضيحي: %s" '
                        'width="200" height="150" loading="lazy" decoding="async"></div>'
                        % (page["h1"], page["answer_html"], BASE_URL, art, page.get("art_alt", page["h1"])))

        else:
            body.append('    <h1>%s</h1>' % page["h1"])
            body.append('    <div class="answer">%s</div>' % page["answer_html"])
    _top = ""
    if page.get("review_html"):
        _top += page["review_html"] + "\n"
    body.append(_top + page["body_html"])
    if page.get("updated"):
        body.append(page["updated"])
    body.append('  </article>')
    if page.get("cta"):
        body.append("""  <aside class="cta wrap" aria-label="طلب الخدمة">
      <p>%s</p>
      <div class="cta-btns">
      <a class="btn" href="%s" rel="noopener">%s<span>اطلب الخدمة عبر واتساب</span></a>
      %s
      </div>
    </aside>""" % (page["cta"], WA, WA_ICON,
                   ('<a class="btn btn-quote" href="%s" rel="noopener" target="_blank">اطلب عرض سعر</a>' % page["quote_link"]) if page.get("quote_link") else ""))
    body.append('<a class="sticky-wa" href="%s" rel="noopener" aria-label="تواصل عبر واتساب">'
                '%s<span>تواصل واتساب</span></a>' % (WA, WA_ICON))
    body.append('</main>')
    body.append(FOOTER.format(brand=BRAND, services=url_for("services.html"),
                              about=url_for("about.html"), contact=url_for("contact.html"),
                              samples=url_for("samples.html"),
                              privacy=url_for("privacy.html"), wa=WA))
    body.append('<script src="%sassets/js/main.js?v=%s" defer></script>' % (BASE_URL, ASSET_V_JS))
    body.append('</body>\n</html>\n')
    return (head + "\n" + "\n".join(body)).replace("{B}", BASE_URL)


# ---------------------------------------------------------------- assembly
def cards_html():
    out = []
    for slug, name, desc in SERVICE_CARDS:
        out.append(
            '<a class="card" href="%sservices/%s.html">'
            '<img src="%sassets/img/art-%s.svg" alt="رسم توضيحي: %s" width="200" height="150" '
            'loading="lazy" decoding="async">'
            '<span class="card-t">%s</span><span class="card-d">%s</span></a>'
            % (BASE_URL, slug, BASE_URL, slug, name, name, desc))
    return '\n        '.join(out)


def service_page(s):
    rel = [SERVICE_BY_SLUG[x] for x in s["related"]]
    rel_html = "\n      ".join(
        '<li><a href="%s">%s</a></li>' % (url_for("services/%s.html" % r["slug"]), r["link_text"])
        for r in rel)
    secs = []
    for h2, body in s["sections"]:
        chunk = ['    <section>', '      <h2>%s</h2>' % h2]
        for block in body:
            if isinstance(block, list):
                chunk.append("      " + bullets(block))
            else:
                chunk.append("      <p>%s</p>" % block)
        chunk.append("    </section>")
        secs.append("\n".join(chunk))
    faq_html = "\n      ".join(
        '<div class="faq-item">\n        <h3>%s</h3>\n        <p>%s</p>\n      </div>' % (q, a)
        for q, a in s["faqs"])
    if s.get("extra_faq"):
        q, a = s["extra_faq"]
        faq_html += '\n      <div class="faq-item">\n        <h3>%s</h3>\n        <p>%s</p>\n      </div>' % (q, a)
    body_html = "\n".join([
        '    <section>',
        '      <h2>1. ما هي خدمة %s ولمن تصلح؟</h2>' % s["short"],
        '      <p>%s</p>' % s["what"],
        '      <p><strong>لمن تصلح:</strong> %s</p>' % s["who"],
        '      <p><strong>ما يستلمه العميل:</strong></p>',
        '      ' + bullets(s["gets"]),
        '    </section>',
        '    <section>',
        '      <h2>2. لماذا لا تكفي الطريقة القديمة؟</h2>',
        '      <p>%s</p>' % s["old_way"],
        '    </section>',
        "\n".join(secs),
        '    <section>',
        '      <h2>10. %s</h2>' % s["vs"]["title"],
        '      <p>%s</p>' % s["vs"]["intro"],
        '      ' + table(s["vs"]),
        '    </section>',
        '    <section>',
        '      <h2>11. مقارنة سريعة: الصياغة التي تحمي مقابل الصياغة التي تُكلّف</h2>',
        '      ' + table(s["compare"]),
        '    </section>',
        '    <section>',
        '      <h2>12. مثال عملي</h2>',
        '      ' + paragraphs(s["example"]),
        '    </section>',
        '    <section>',
        '      <h2>13. أخطاء شائعة</h2>',
        '      ' + bullets(s["mistakes"]),
        '    </section>',
        '    <section>',
        '      <h2>14. كيف تعرف أنك نجحت؟</h2>',
        '      <p>شرط القبول لهذه الخدمة قبل التسليم، ويُقاس عليها:</p>',
        '      ' + bullets(s["success"]),
        '    </section>',
        (PREP_BLOCK % (s["short"], s["prep_intro"], bullets(s["prep"])) if s.get("prep") else ""),
        '    <section>',
        '      <h2>16. الخلاصة</h2>',
        '      ' + paragraphs(s["conclusion"]),
        '    </section>',
        '    <section>',
        '      <h2>أسئلة شائعة عن %s</h2>' % s["keyword"],
        '      ' + faq_html,
        '    </section>',
        (ARTICLES_BLOCK % "\n".join(
            '<li><a href="%s">%s</a></li>' % (url_for("services/%s/%s.html" % (s["slug"], a["slug"])), a["nav"])
            for a in SUB_ARTICLES.get(s["slug"], []))
         if SUB_ARTICLES.get(s["slug"]) else ""),
        '    <section>',
        '      <h2>خدمات مرتبطة</h2>',
        '      <ul class="related">',
        '      ' + rel_html,
        '      </ul>',
        '    </section>',
    ])
    return {
        "path": "services/%s.html" % s["slug"],
        "title": s["title"],
        "desc": s["desc"],
        "h1": s["h1"],
        "answer_html": '<p class="q">%s</p><p>%s</p>' % (s["answer_q"], _with_tail(s["slug"], s["answer_a"])),
        "body_html": body_html,
        "crumbs": [("الرئيسية", ""), ("الخدمات", "services.html"), (s["short"], None)],
        "faqs": s["faqs"] + ([s["extra_faq"]] if s.get("extra_faq") else []),
        "cta": s["cta"],
        "art": s["slug"],
        "art_alt": ART_ALT.get(s["slug"], DEFAULT_ART_ALT),
        "badge": RATING_BADGE,
        "review_html": review_html(s["slug"]),
        "quote_link": wa_quote("أريد عرض سعر لخدمة: " + s["short"]),
        "updated": updated_html("services/%s.html" % s["slug"]),
    }


AR_NUM_WORDS = {3: "ثلاثة", 4: "أربعة", 5: "خمسة", 6: "ستة", 7: "سبعة",
                8: "ثمانية", 9: "تسعة", 10: "عشرة", 11: "أحد عشر", 12: "اثنا عشر"}


def fit_number(text, n):
    """Replace the first numeral in a title/description with the real section count."""
    import re as _re
    m = _re.search(r"[0-9]+|[٠-٩]+", text)
    if not m:
        return text
    return text[:m.start()] + str(n) + text[m.end():]


def fit_word_number(text, n):
    """Align the spelled-out count ('بستة بنود') with the real section count."""
    import re as _re
    word = AR_NUM_WORDS.get(n)
    if not word:
        return text
    pat = r"ب(ثلاثة|أربعة|خمسة|ستة|سبعة|ثمانية|تسعة|عشرة)(?=\s)"
    return _re.sub(pat, "ب" + word, text, count=1)


def article_page(a, parent):
    sections = [(h, list(b)) for h, b in a["sections"]]
    for _idx, (_h, _paras) in OVERRIDES.get(a["slug"], {}).items():
        if 0 <= _idx < len(sections):
            sections[_idx] = (_h, list(_paras))
    extra = EXTRA_SECTIONS.get(a["slug"])
    if extra:
        for idx, paras in extra:
            if idx == -1:
                idx = len(sections) - 1
            if 0 <= idx < len(sections):
                sections[idx][1].extend(paras)
    secs = []
    for h2, body in sections:
        chunk = ['    <section>', '      <h2>%s</h2>' % h2]
        for block in body:
            chunk.append("      " + (bullets(block) if isinstance(block, list) else "<p>%s</p>" % block))
        chunk.append("    </section>")
        secs.append("\n".join(chunk))
    n = len(sections)
    faq_html = "\n      ".join(
        '<div class="faq-item">\n        <h3>%s</h3>\n        <p>%s</p>\n      </div>' % (q, x)
        for q, x in a["faqs"])
    rel_items = list(a["related"])
    sib = [x for x in SUB_ARTICLES.get(parent["slug"], []) if x["slug"] != a["slug"]]
    sib_paths = set("services/%s/%s.html" % (parent["slug"], x["slug"]) for x in sib)
    have = sum(1 for _t, pth in rel_items if pth in sib_paths)
    for x in sib:
        if have >= 2:
            break
        pth = "services/%s/%s.html" % (parent["slug"], x["slug"])
        if pth in sib_paths and all(pth != _p for _t, _p in rel_items):
            rel_items.append((x["nav"], pth))
            have += 1
    rel_html = "\n      ".join('<li><a href="%s">%s</a></li>' % (url_for(pth), txt)
                                for txt, pth in rel_items)
    body_html = "\n".join([
        '    <p class="parent-link">هذا المقال جزء من صفحة <a href="%s">%s</a>.</p>'
        % (url_for("services/%s.html" % parent["slug"]), parent["link_text"]),
        "\n".join(secs),
        '    <section>',
        '      <h2>مقارنة سريعة: صياغة تحمي مقابل صياغة تُكلّف</h2>',
        '      ' + table(a["compare"]),
        '    </section>',
        '    <section>',
        '      <h2>أخطاء شائعة</h2>',
        '      ' + bullets(a["mistakes"]),
        '    </section>',
        '    <section>',
        '      <h2>كيف تعرف أنك نجحت؟</h2>',
        '      ' + bullets(a["success"]),
        '    </section>',
        '    <section>',
        '      <h2>الخلاصة</h2>',
        '      ' + paragraphs(a["conclusion"]),
        '    </section>',
        '    <section>',
        '      <h2>أسئلة شائعة</h2>',
        '      ' + faq_html,
        '    </section>',
        '    <section>',
        '      <h2>اقرأ أيضًا</h2>',
        '      <ul class="related">',
        '      ' + rel_html,
        '      </ul>',
        '    </section>',
    ])
    cnt = len(a["sections"])
    return {
        "path": "services/%s/%s.html" % (parent["slug"], a["slug"]),
        "title": fit_number(a["title"], cnt),
        "desc": fit_number(a["desc"], cnt),
        "h1": fit_number(a["h1"], cnt),
        "answer_html": '<p class="q">%s</p><p>%s</p>' % (
            a["answer_q"],
            gen_answer(_with_tail(a["slug"], ANSWER_FIX.get(a["slug"], a["answer_a"])), cnt)),
        "body_html": body_html,
        "crumbs": [("الرئيسية", ""), ("الخدمات", "services.html"), (parent["short"], "services/%s.html" % parent["slug"]), (a["nav"], None)],
        "faqs": a["faqs"],
        "cta": a["cta"],
        "art": parent["slug"],
        "og_type": "article",
        "art_alt": ART_ALT.get(parent["slug"], DEFAULT_ART_ALT),
        "updated": updated_html("services/%s/%s.html" % (parent["slug"], a["slug"])),
    }


def faq_page():
    from content.faq import FAQ_GROUPS, FAQ_PAGE
    blocks = []
    faqs = []
    for gi, (group, items) in enumerate(FAQ_GROUPS, start=1):
        blocks.append('    <section>')
        blocks.append('      <h2>%d. %s</h2>' % (gi, group))
        for q, a, path, label in items:
            blocks.append('      <div class="faq-item">')
            blocks.append('        <h3>%s</h3>' % q)
            blocks.append('        <p>%s</p>' % a)
            blocks.append('        <p class="faq-more"><a href="%s">%s</a></p>' % (url_for(path), label))
            blocks.append('      </div>')
            faqs.append((q, a))
        blocks.append('    </section>')
    page = dict(FAQ_PAGE)
    page["body_html"] = "\n".join(blocks)
    page["crumbs"] = [("الرئيسية", ""), ("الأسئلة الشائعة", None)]
    page["faqs"] = faqs
    page["updated"] = updated_html("faq.html")
    page["badge"] = RATING_BADGE
    page["quote_link"] = wa_quote("أريد عرض سعر لعقد")
    page["answer_html"] = '<p class="q">%s</p><p>%s</p>' % (page["answer_q"], page["answer_a"])
    return page


def write(path, text):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    os.makedirs(OUT, exist_ok=True)
    for name in os.listdir(OUT):
        if name == ".git":
            continue
        p_ = os.path.join(OUT, name)
        shutil.rmtree(p_) if os.path.isdir(p_) else os.remove(p_)

    pages = []
    home = dict(HOME)
    home["body_html"] = home["body_html"].replace("{CARDS}", cards_html())
    if home.get("steps"):
        _st = ['<ol class="steps">']
        for i, (t, d) in enumerate(home["steps"], start=1):
            _st.append('  <li><span class="step-n">%d</span><span class="step-t">%s</span><span class="step-d">%s</span></li>' % (i, t, d))
        _st.append('</ol>')
        home["body_html"] = home["body_html"].replace("{STEPS}", "\n      ".join(_st))
    pages.append(("index.html", home))
    pages.append(("services.html", SERVICES_HUB))
    for s in SERVICES:
        pages.append(("services/%s.html" % s["slug"], service_page(s)))
    sub_paths = []
    for parent_slug, arts in SUB_ARTICLES.items():
        parent = SERVICE_BY_SLUG[parent_slug]
        for a in arts:
            pg = article_page(a, parent)
            pages.append((pg["path"], pg))
            sub_paths.append(pg["path"])
    pages.append(("samples.html", SAMPLES))
    pages.append(("about.html", ABOUT))
    pages.append(("contact.html", CONTACT))
    pages.append(("privacy.html", PRIVACY))
    pages.append(("faq.html", faq_page()))

    for path, page in pages:
        tail = ANSWER_TAIL.get(path)
        if tail and page.get("answer_html", "").rstrip().endswith("</p>"):
            page["answer_html"] = page["answer_html"].rstrip()[:-4].rstrip() + " " + tail + "</p>"
        write(path, render(page))

    # 404
    write("404.html", render({
        "path": "404.html",
        "title": "الصفحة غير موجودة | " + BRAND,
        "desc": "الصفحة التي تبحث عنها غير موجودة. تصفح قائمة الخدمات أو تواصل معنا.",
        "h1": "الصفحة غير موجودة: 3 خطوات للوصول إلى ما تبحث عنه",
        "answer_html": "<p>الرابط الذي فتحته غير صحيح أو تغيّر. يمكنك الوصول إلى الخدمات من القائمة أو من صفحة الخدمات مباشرة.</p>",
        "body_html": """    <section>
      <h2>1. تحقق من الرابط</h2>
      <p>أحيانًا يكون الخطأ في حرف واحد في العنوان. أعد كتابة العنوان من بدايته أو ارجع إلى الصفحة السابقة.</p>
    </section>
    <section>
      <h2>2. ابدأ من صفحة الخدمات</h2>
      <p><a href="%s">صفحة الخدمات</a> تجمع كل الخدمات السبع عشرة مع وصف كل خدمة وما يستلمه العميل.</p>
    </section>
    <section>
      <h2>3. اسأل مباشرة</h2>
      <p>إذا وصلت إلى رابط من محادثة أو ملف قديم، أرسل لنا اسم الخدمة في واتساب ونرسل لك الرابط الصحيح.</p>
    </section>""" % url_for("services.html"),
        "crumbs": None,
        "faqs": None,
        "cta": "تحتاج خدمة محددة ولا تجد صفحتها؟ اسأل مباشرة.",
    }))
    # noindex for 404
    p = os.path.join(OUT, "404.html")
    t = open(p, encoding="utf-8").read().replace(
        '<meta name="robots" content="index,follow,max-image-preview:large">',
        '<meta name="robots" content="noindex,follow">')
    open(p, "w", encoding="utf-8").write(t)

    # sitemap: indexable pages only
    urls = ["", "services.html"] + ["services/%s.html" % s["slug"] for s in SERVICES] + \
           sub_paths + ["samples.html", "about.html", "contact.html", "privacy.html", "faq.html"]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append("  <url><loc>%s</loc><changefreq>monthly</changefreq><priority>%s</priority></url>"
                  % (url_for(u), "1.0" if u == "" else ("0.9" if u.startswith("services") else "0.5")))
    sm.append("</urlset>\n")
    write("sitemap.xml", "\n".join(sm))
    write("robots.txt", "User-agent: *\nAllow: /\nDisallow: /404.html\n\nSitemap: %s\nSitemap: %s\n"
          % (url_for("sitemap.xml"), url_for("en/sitemap.xml")))
    write(".nojekyll", "")

    # static assets copied from src/
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src")
    if os.path.isdir(src):
        for root, _, files in os.walk(src):
            for f in files:
                rel = os.path.relpath(os.path.join(root, f), src)
                dst = os.path.join(OUT, rel)
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copy2(os.path.join(root, f), dst)

    print("built %d pages -> %s" % (len(pages), OUT))


if __name__ == "__main__":
    main()
