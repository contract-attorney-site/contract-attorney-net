# -*- coding: utf-8 -*-
"""English site builder: renders /en/ pages from content/en_pages.py.

Reuses the Arabic assets (CSS/JS/fonts) and writes into <SITE_OUT>/en/.
"""
import hashlib
import re
import html
import re
import json
import os
import shutil

BASE_URL = (os.environ.get("SITE_BASE") or "https://lawyer.arabiccontracts.com/").rstrip("/") + "/"
OUT = os.environ.get("SITE_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
EN_OUT = os.path.join(OUT, "en")

BRAND = "Contract Lawyer"
BRAND_AR = "محامي عقود"
WA = "https://wa.me/201094475294"
WA_ICON = '<svg class="wa-ico" viewBox="0 0 24 24" width="26" height="26" aria-hidden="true" focusable="false"><path fill="#ffffff" d="M12 2.2A9.8 9.8 0 0 0 3.6 17l-1.3 4.6 4.7-1.3A9.8 9.8 0 1 0 12 2.2zm0 1.9a7.9 7.9 0 1 1-4 14.7l-.3-.2-2.7.7.7-2.6-.2-.3A7.9 7.9 0 0 1 12 4.1z"/><path fill="#ffffff" d="M9.1 7.6c.2 0 .4 0 .5.3l.9 2c.1.2 0 .4-.1.6l-.5.6c-.1.1-.2.3 0 .6.4.7 1 1.3 1.7 1.8.6.4 1.1.6 1.4.7.2.1.4 0 .5-.1l.6-.7c.2-.2.3-.2.5-.1l2 .9c.2.1.3.2.3.4 0 .6-.2 1.4-.7 1.8-.4.4-1 .7-1.7.6-1.2-.1-2.7-.8-4-2-1.3-1.2-2.2-2.6-2.4-3.7-.1-.7.1-1.4.5-1.9.2-.3.6-.5.9-.5z"/></svg>'
EN_BASE = BASE_URL + "en/"

from content.en_extra import EN_SERVICE_EXTRA
from content.en_extra2 import EN_SERVICE_S4
from content.en_extra3 import EN_SERVICE_NEED
from content.en_extra4 import EN_SERVICE_S5
from content.en_pages import EN_HOME, EN_SERVICES_HUB, EN_ABOUT, EN_CONTACT, EN_PRIVACY, EN_SERVICES, EN_SAMPLES


def _v(rel):
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), rel)
    with open(p, "rb") as f:
        return hashlib.sha1(f.read()).hexdigest()[:8]


ASSET_V_CSS = _v("src/assets/css/style.css")
ASSET_V_JS = _v("src/assets/js/main.js")


def esc(s):
    return html.escape(s, quote=True)


def en_url(path):
    return EN_BASE + ("" if path in ("index.html", "en/index.html") else path)


def ar_url(path):
    return BASE_URL + ("" if path == "index.html" else path)


def jsonld(page_path, page):
    url = en_url(page_path)
    graph = [
        {
            "@type": "Organization",
            "@id": EN_BASE + "#organization",
            "name": BRAND,
            "alternateName": "Arabic Contracts Lawyer",
            "url": EN_BASE,
            "logo": {"@type": "ImageObject", "url": BASE_URL + "assets/img/logo.svg"},
            "description": "Contract drafting and review practice serving companies and individuals across the Gulf and the wider Arab region.",
        },
        {
            "@type": "LegalService",
            "@id": url + "#legalservice",
            "name": BRAND,
            "alternateName": "Arabic Contracts Lawyer",
            "url": EN_BASE,
            "image": BASE_URL + "assets/img/og-cover.png",
            "description": "Contract drafting and review for companies and individuals, delivered remotely across the Gulf and the wider Arab region.",
            "areaServed": ["SA", "AE", "KW", "QA", "EG", "AR"],
            "knowsLanguage": ["ar", "en"],
            "priceRange": "Quote on request",
            "contactPoint": [{
                "@type": "ContactPoint",
                "contactType": "customer support",
                "availableLanguage": ["ar", "en"],
                "url": WA,
            }],
        },
        {
            "@type": "WebSite",
            "@id": EN_BASE + "#website",
            "url": EN_BASE,
            "name": BRAND,
            "inLanguage": "en",
            "publisher": {"@id": EN_BASE + "#organization"},
        },
    ]
    crumbs = page.get("crumbs")
    if crumbs:
        items = []
        for i, (label, href) in enumerate(crumbs, start=1):
            item = {"@type": "ListItem", "position": i, "name": label}
            if href is not None:
                item["item"] = EN_BASE + href
            items.append(item)
        graph.append({"@type": "BreadcrumbList", "@id": url + "#breadcrumbs", "itemListElement": items})
    if page.get("faqs"):
        graph.append({
            "@type": "FAQPage",
            "@id": url + "#faq",
            "mainEntity": [{
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            } for q, a in page["faqs"]],
        })
    return graph


HEAD = """<!doctype html>
<html lang="en" dir="ltr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="ar" href="{ar}">
  <link rel="alternate" hreflang="en" href="{url}">
  <link rel="alternate" hreflang="x-default" href="{ar}">
  <meta name="robots" content="index,follow,max-image-preview:large">
  <meta name="theme-color" content="#12263A">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{brand}">
  <meta property="og:locale" content="en_US">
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
<body>"""

HEADER = """<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{home}">
      <img src="{logo}" alt="Contract Lawyer" width="28" height="28" loading="eager" decoding="async">
      <span>{brand}</span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav id="site-nav" class="site-nav" aria-label="Main navigation">
      <a href="{home}">Home</a>
      <a href="{services}">Services</a>
      <a href="{samples}">Samples</a>
      <a href="{about}">About</a>
      <a href="{contact}">Contact</a>
      <a href="{ar}" hreflang="ar" lang="ar">العربية</a>
    </nav>
  </div>
</header>"""

FOOTER = """<footer class="site-footer">
  <div class="wrap">
    <div class="foot-brand">{brand}</div>
    <div class="foot-title">Services</div>
    <ul>
      <li><a href="{services}">All contract services</a></li>
      <li><a href="{samples}">Sample clauses</a></li>
      <li><a href="{about}">About us</a></li>
      <li><a href="{contact}">Contact</a></li>
      <li><a href="{privacy}">Privacy policy</a></li>
      <li><a href="{ar}" hreflang="ar" lang="ar">النسخة العربية</a></li>
    </ul>
    <div class="foot-bottom">Contract drafting and review, delivered remotely. This site is informational and is not legal advice for a specific case.</div>
  </div>
</footer>
<a class="sticky-wa" href="{wa}" rel="noopener" aria-label="Chat on WhatsApp">
  {icon}<span>Chat on WhatsApp</span>
</a>"""


def crumbs_html(crumbs):
    parts = []
    for label, href in crumbs:
        if href is None:
            parts.append('<span aria-current="page">%s</span>' % esc(label))
        else:
            parts.append('<a href="%s">%s</a>' % (EN_BASE + href, esc(label)))
    return '<nav class="crumbs" aria-label="Breadcrumb">%s</nav>' % " / ".join(parts)


def render(path, page):
    if page.get("slug"):
        ex0 = EN_SERVICE_EXTRA.get(page["slug"])
        if ex0:
            page = dict(page)
            page["h1"] = ex0["h1"]
            page["title"] = ex0["h1"] + " | Contract Lawyer"
    url = en_url(path)
    ar_equiv = page.get("ar_equiv", "")
    ar_link = ar_url(ar_equiv) if ar_equiv is not None else BASE_URL
    ld = jsonld(path, page)
    ld_html = "\n  ".join(
        '<script type="application/ld+json">%s</script>'
        % json.dumps(x, ensure_ascii=False, separators=(",", ":")) for x in ld)

    head = HEAD.format(title=esc(page["title"]), desc=esc(page["desc"]), url=url,
                       ar=ar_link, brand=BRAND, og=BASE_URL + "assets/img/og-cover.png",
                       base=BASE_URL, cssv=ASSET_V_CSS, ld=ld_html)

    body = [HEADER.format(home=EN_BASE, logo=BASE_URL + "assets/img/logo.svg", brand=BRAND,
                          services=EN_BASE + "services.html", samples=EN_BASE + "samples.html",
                          about=EN_BASE + "about.html", contact=EN_BASE + "contact.html",
                          ar=ar_link),
            '<main id="main">']
    if page.get("crumbs"):
        body.append('  <div class="wrap">%s</div>' % crumbs_html(page["crumbs"]))
    if page.get("hero"):
        body.append('<section class="hero">')
        body.append('  <div class="wrap hero-grid">')
        body.append('    <div class="hero-copy">')
        body.append('      <h1>%s</h1>' % page["h1"])
        body.append('      <div class="answer">%s</div>' % page["answer_html"])
        body.append('      <a class="btn btn-lg btn-wa" href="%s" rel="noopener">'
                    '%s<span>Ask on WhatsApp</span></a>' % (WA, WA_ICON))
        body.append('    </div>')
        body.append('    <div class="hero-art"><img src="%sassets/img/art-hero.svg" '
                    'alt="Illustration: scales of justice beside a contract page and a gold seal" '
                    'width="200" height="150" fetchpriority="high" decoding="async"></div>' % BASE_URL)
        body.append('  </div>')
        body.append('  <div class="wrap"><ul class="trust">'
                    '<li><strong>20+</strong> years of practice</li>'
                    '<li><strong>48</strong> hours turnaround</li>'
                    '<li>Remote delivery</li>'
                    '</ul></div>')
        body.append('</section>')
    else:
        body.append('<section class="page-head"><div class="wrap">')
        body.append('  <h1>%s</h1>' % page["h1"])
        body.append('  <div class="answer">%s</div>' % page["answer_html"])
        body.append('</div></section>')
    body.append('  <div class="wrap page">')
    html_body = page["body_html"]
    if "{SERVICES}" in html_body:
        html_body = html_body.replace("{SERVICES}", "".join(
            '<li><a href="%sservices/%s.html">%s</a></li>' % (EN_BASE, x["slug"], esc(x["short"])) for x in EN_SERVICES))
    groups = {
        "{SERVICES_COMMERCIAL}": ("drafting-commercial-contracts", "supply-contracts", "services-contracts", "management-contracts", "brokerage-contracts", "cooperation-agreement"),
        "{SERVICES_PEOPLE}": ("employment-contracts",),
        "{SERVICES_TECH}": ("websites-apps-contracts", "website-programming-contract", "social-media-management", "marketing-contracts", "maintenance-contracts"),
        "{SERVICES_ADVISORY}": ("nda", "mou", "contract-review", "legal-correspondence", "legal-consultation"),
    }
    for token, pred in groups.items():
        if token in html_body:
            html_body = html_body.replace(token, "".join(
                '<li><a href="%sservices/%s.html">%s</a></li>' % (EN_BASE, x["slug"], esc(x["short"]))
                for x in EN_SERVICES if x["slug"] in pred))
    if page.get("slug"):
        extra_html = ""
        s5 = EN_SERVICE_S5.get(page["slug"])
        s4list = list(EN_SERVICE_S4.get(page["slug"], []))
        if s5:
            s4list.append(s5)
        base_n = len(re.findall(r'<h2>\d+\.', html_body))
        for idx, (hd, paras) in enumerate(s4list, start=1):
            n = base_n + idx
            extra_html += ('\n    <section>\n      <h2>%d. %s</h2>\n      %s\n    </section>'
                           % (n, esc(hd), "\n      ".join("<p>%s</p>" % esc(x) for x in paras)))
        if extra_html:
            marker = '<h2>What you receive</h2>'
            if marker in html_body:
                i = html_body.index(marker)
                j = html_body.rindex('<section', 0, i)
                html_body = html_body[:j] + extra_html + html_body[j:]
            else:
                html_body += extra_html
        need = EN_SERVICE_NEED.get(page["slug"])
        if need:
            need_html = ('\n    <section>\n      <h2>What we need from you</h2>\n      <ul>%s</ul>\n    </section>'
                         % "".join("<li>%s</li>" % esc(x) for x in need))
            marker = '<h2>What you receive</h2>'
            if marker in html_body:
                i = html_body.index(marker); j = html_body.rindex('<section', 0, i)
                html_body = html_body[:j] + need_html + html_body[j:]
            else:
                html_body += need_html
        ex = EN_SERVICE_EXTRA.get(page["slug"])
        if ex:
            title_txt, cols, rows = ex["compare"]
            html_body += ('\n    <section>\n      <h2>Comparison: %s</h2>\n      <p>Two versions of the same paper, side by side on the points that decide most disputes. Read the right-hand column as the sentence that ends up in front of a judge.</p>\n      <div class="table-wrap"><table>'
                          '<thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>\n    </section>'
                          % (title_txt, "".join("<th>%s</th>" % esc(c) for c in cols),
                             "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % esc(c) for c in r) for r in rows)))
            html_body += ('\n    <section>\n      <h2>Common mistakes</h2>\n      <p>These four come up in almost every file we review. Each one is cheap to fix before signature and expensive to argue after it.</p>\n      <ul>%s</ul>\n    </section>'
                          % "".join("<li>%s</li>" % esc(m) for m in ex["mistakes"]))
            html_body += ('\n    <section>\n      <h2>How you know it worked</h2>\n      <p>Success here is not a feeling about the document. It is a short list of things you can check, and that someone else could check for you.</p>\n      <ul>%s</ul>\n    </section>'
                          % "".join("<li>%s</li>" % esc(m) for m in ex["success"]))
    if page.get("related"):
        n = len(re.findall(r"<h2>\d+\.", html_body)) + 1
        html_body += ('\n    <section>\n      <h2>%d. Related pages</h2>\n      <ul>%s</ul>\n    </section>'
                     % (n, "".join('<li><a href="%s">%s</a></li>' % (h, t) for t, h in page["related"])))
    body.append("<article>")
    body.append(html_body)
    body.append("</article>")
    if page.get("faqs"):
        body.append('    <section>')
        body.append('      <h2>Frequently asked questions</h2>')
        for q, a in page["faqs"]:
            body.append('      <div class="faq-item"><h3>%s</h3><p>%s</p></div>' % (esc(q), esc(a)))
        body.append('    </section>')
    if page.get("cta"):
        body.append('    <section class="cta"><p>%s</p>'
                    '<a class="btn" href="%s" rel="noopener">%s<span>Ask on WhatsApp</span></a></section>'
                    % (esc(page["cta"]), WA, WA_ICON))
    body.append('  </div>')
    body.append('</main>')
    body.append(FOOTER.format(icon=WA_ICON, brand=BRAND, services=EN_BASE + "services.html",
                              samples=EN_BASE + "samples.html", about=EN_BASE + "about.html",
                              contact=EN_BASE + "contact.html", privacy=EN_BASE + "privacy.html",
                              ar=BASE_URL, wa=WA, base=BASE_URL))
    body.append('<script src="%sassets/js/main.js?v=%s" defer></script>' % (BASE_URL, ASSET_V_JS))
    body.append('</body>\n</html>\n')
    return head + "\n" + "\n".join(body)


def write(rel, text):
    full = os.path.join(EN_OUT, rel)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    if os.path.isdir(EN_OUT):
        shutil.rmtree(EN_OUT)
    os.makedirs(EN_OUT, exist_ok=True)

    pages = [("index.html", EN_HOME), ("services.html", EN_SERVICES_HUB),
             ("samples.html", EN_SAMPLES), ("about.html", EN_ABOUT),
             ("contact.html", EN_CONTACT), ("privacy.html", EN_PRIVACY)]
    for s in EN_SERVICES:
        pages.append(("services/%s.html" % s["slug"], s))
    for path, page in pages:
        write(path, render(path, page))

    # English sitemap for the /en/ tree
    urls = [""] + [p for p, _ in pages if p != "index.html"]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append("  <url><loc>%s</loc><changefreq>monthly</changefreq><priority>%s</priority></url>"
                  % (EN_BASE + u, "0.9" if u in ("", "services.html") else "0.6"))
    sm.append("</urlset>\n")
    write("sitemap.xml", "\n".join(sm))
    print("built %d English pages -> %s" % (len(pages), EN_OUT))


if __name__ == "__main__":
    main()
