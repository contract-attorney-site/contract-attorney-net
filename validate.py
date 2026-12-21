#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validate the built site against the publishing checklist."""
import glob
import json
import os
import re
import sys
from html.parser import HTMLParser

ROOT = os.environ.get("SITE_DIR") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
BASE = os.environ.get("SITE_BASE", "https://contract-attorney-site.github.io/contract-attorney-net/").rstrip("/") + "/"

problems = []


def _types(data):
    if "@graph" in data:
        return [n.get("@type") for n in data["@graph"]]
    return [data.get("@type")]
notes = []


def add(msg):
    problems.append(msg)


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.h1 = []
        self.h2 = []
        self.h3 = []
        self.text = []
        self.meta = {}
        self.links = []
        self.canonical = None
        self.imgs = []
        self.jsonld = []
        self._in = None
        self._buf = []
        self._script = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("h1", "h2", "h3"):
            self._in = tag
            self._buf = []
        elif tag == "meta":
            if a.get("name"):
                self.meta[a["name"]] = a.get("content", "")
            if a.get("property"):
                self.meta[a["property"]] = a.get("content", "")
        elif tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href")
        elif tag == "a":
            self.links.append(a.get("href", ""))
        elif tag == "img":
            self.imgs.append(a)
        elif tag == "script" and a.get("type") == "application/ld+json":
            self._script = []
        elif tag == "title":
            self._in = "title"
            self._buf = []

    def handle_endtag(self, tag):
        if tag in ("h1", "h2", "h3") and self._in == tag:
            txt = " ".join("".join(self._buf).split())
            getattr(self, tag).append(txt)
            self._in = None
        elif tag == "title" and self._in == "title":
            self.meta["_title"] = " ".join("".join(self._buf).split())
            self._in = None
        elif tag == "script" and self._script is not None:
            self.jsonld.append("".join(self._script))
            self._script = None

    def handle_data(self, d):
        if self._in:
            self._buf.append(d)
        if self._script is not None:
            self._script.append(d)
            return
        self.text.append(d)


pages = sorted(glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True))
titles = {}
total_words = {}

for path in pages:
    rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
    raw = open(path, encoding="utf-8").read()
    p = P()
    p.feed(raw)
    txt = " ".join(" ".join(p.text).split())
    total_words[rel] = len(txt.split())

    # one h1 with text
    if len(p.h1) != 1:
        add("%s: h1 count = %d" % (rel, len(p.h1)))
    elif not p.h1[0].strip():
        add("%s: h1 empty" % rel)

    # title / description
    t = p.meta.get("_title", "")
    if not t:
        add("%s: missing <title>" % rel)
    if t in titles:
        add("%s: duplicate title with %s" % (rel, titles[t]))
    titles[t] = rel
    if not p.meta.get("description"):
        add("%s: missing meta description" % rel)
    elif not (110 <= len(p.meta["description"]) <= 175):
        notes.append("%s: description length %d" % (rel, len(p.meta["description"])))

    # canonical
    if rel == "index.html":
        expect = BASE
    elif rel == "en/index.html":
        expect = BASE + "en/"
    else:
        expect = BASE + rel
    if not p.canonical:
        add("%s: missing canonical" % rel)
    elif p.canonical != expect:
        add("%s: canonical %s != %s" % (rel, p.canonical, expect))

    # og
    for k in ("og:title", "og:description", "og:image", "og:url"):
        if not p.meta.get(k):
            add("%s: missing %s" % (rel, k))

    # json-ld
    alltypes = []
    for blk in p.jsonld:
        try:
            data = json.loads(blk)
        except Exception as e:
            add("%s: invalid JSON-LD (%s)" % (rel, e))
            continue
        alltypes.extend(_types(data))

    for need in ("Organization", "WebSite", "LegalService"):
        if need not in alltypes:
            add("%s: JSON-LD missing %s" % (rel, need))

    # FAQ schema on pages that show FAQs
    if "faq-item" in raw:
        ok = False
        for blk in p.jsonld:
            if "FAQPage" in blk:
                ok = True
        if not ok:
            add("%s: FAQ section without FAQPage schema" % rel)

    # breadcrumbs on inner pages
    if rel not in ("index.html", "en/index.html") and "BreadcrumbList" not in raw and rel != "404.html":
        add("%s: missing BreadcrumbList" % rel)

    # noindex only on 404
    robots = p.meta.get("robots", "")
    if rel == "404.html" and "noindex" not in robots:
        add("%s: 404 not noindex" % rel)
    if rel != "404.html" and "noindex" in robots:
        add("%s: unexpectedly noindex" % rel)

    # images need alt
    for im in p.imgs:
        if "alt" not in im:
            add("%s: image without alt (%s)" % (rel, im.get("src")))

    # content hygiene on visible text
    low = txt
    for bad, label in [
        ("دولار", "price word"),
        ("ريال", "price word"),
        ("جنيه", "price word"),
        ("$", "dollar sign"),
        ("201094475294", "phone digits in text"),
        ("94475294", "phone digits in text"),
        ("example.com", "example.com"),
        ("<p>", "raw HTML as text"),
        ("&lt;", "raw HTML as text"),
    ]:
        if bad in low:
            add("%s: contains %s" % (rel, label))

    # internal links resolve
    for href in p.links:
        if href.startswith(BASE):
            target = href[len(BASE):]
            if target and not target.startswith("#"):
                tpath = os.path.join(ROOT, target.split("#")[0].split("?")[0])
                if not os.path.exists(tpath):
                    add("%s: broken internal link %s" % (rel, href))

    # language/direction
    if rel.startswith("en/"):
        if '<html lang="en" dir="ltr">' not in raw:
            add("%s: missing lang/dir" % rel)
    elif '<html lang="ar" dir="rtl">' not in raw:
        add("%s: missing lang/dir" % rel)

# sitemap
sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
for loc in locs:
    target = loc[len(BASE):]
    f = os.path.join(ROOT, target or "index.html")
    if not os.path.exists(f):
        add("sitemap: %s has no file" % loc)
if "404" in sm:
    add("sitemap: contains 404")
robots = open(os.path.join(ROOT, "robots.txt"), encoding="utf-8").read()
if BASE + "sitemap.xml" not in robots:
    add("robots.txt: does not reference sitemap")

# word counts for the main content pages
print("pages:", len(pages))
for rel, w in sorted(total_words.items(), key=lambda x: x[1]):
    print("  %-46s %5d words" % (rel, w))
print("\nsitemap urls:", len(locs))
if notes:
    print("\nnotes:")
    for n in notes:
        print("  -", n)
if problems:
    print("\nPROBLEMS (%d):" % len(problems))
    for x in problems:
        print("  -", x)
    sys.exit(1)
print("\nOK: all checks passed")
