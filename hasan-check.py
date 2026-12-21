#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""hasan-check.py — بوابة النشر: فحص كل صفحة على قواعد منهج حسن.

الاستخدام:
    python3 hasan-check.py            # يفحص site/ (أو SITE_BASE)
    python3 hasan-check.py --verbose  # يطبع كل بند لكل صفحة

المخرج: عدد الصفحات الناجحة/الفاشلة، وأنهي بند فشل في كل صفحة.
كود الخروج 1 لو فيه أي فشل.
"""
import glob
import json
import os
import re
import sys
from html.parser import HTMLParser

ROOT = os.environ.get("SITE_DIR") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
BASE = os.environ.get("SITE_BASE", "https://lawyer.arabiccontracts.com/").rstrip("/") + "/"

PRICE_WORDS = ["دولار", "ريال", "جنيه", "درهم", "دينار", "$", "€", "﷼"]
PHONE_FRAGMENTS = ["201094475294", "94475294", "01094475294"]
PERSON_NAMES = ["عبدالعزيز", "محمد عبدالعزيز", "abdelaziz", "Abdelaziz"]
SERVICE_WORDS = (800, 1400)
# استثناءات موثقة: صفحة 404 أداة لا مقال؛ والرئيسية وصفحة الخدمات فهارس تربط كل الخدمات؛
# وصفحة الأسئلة الشائعة فهرس يربط كل سؤال بالمقال الذي يجيب عنه (18 رابطًا مقصودة)
EXEMPT = {
    "404.html": {"answer-words", "h2-count", "h2-numbered", "internal-links"},
    "index.html": {"internal-links"},
    "services.html": {"internal-links"},
    "en/index.html": {"internal-links"},
    "en/services.html": {"internal-links"},
    "faq.html": {"internal-links"},
}
DESC_LEN = (40, 160)
DESC_LEN_EN = (40, 170)
ANSWER_EN = (40, 70)


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.h1, self.h2, self.h3 = [], [], []
        self.meta, self.links, self.imgs, self.jsonld = {}, [], [], []
        self.canonical = None
        self.text = []
        self.article_text = []
        self._in_article = 0
        self._capture = None
        self._buf = []
        self._script = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.stack.append(tag)
        if tag == "article":
            self._in_article += 1
        if tag in ("h1", "h2", "h3"):
            self._capture = tag
            self._buf = []
        elif tag == "title":
            self._capture = "title"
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

    def handle_endtag(self, tag):
        if tag == "article" and self._in_article:
            self._in_article -= 1
        if tag in ("h1", "h2", "h3") and self._capture == tag:
            getattr(self, tag).append(" ".join("".join(self._buf).split()))
            self._capture = None
        elif tag == "title" and self._capture == "title":
            self.meta["_title"] = " ".join("".join(self._buf).split())
            self._capture = None
        elif tag == "script" and self._script is not None:
            self.jsonld.append("".join(self._script))
            self._script = None
        if self.stack:
            self.stack.pop()

    def handle_data(self, d):
        if self._capture:
            self._buf.append(d)
        if self._script is not None:
            self._script.append(d)
            return
        self.text.append(d)
        if self._in_article:
            self.article_text.append(d)


def words(s):
    return len([w for w in re.split(r"\s+", s.strip()) if w])


def between_h1_and_first_h2(html):
    m = re.search(r"</h1>(.*?)<h2", html, re.S)
    if not m:
        return ""
    chunk = re.sub(r"<script.*?</script>", " ", m.group(1), flags=re.S)
    chunk = re.sub(r"<[^>]+>", " ", chunk)
    return " ".join(chunk.split())


def check(path, verbose=False):
    rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
    raw = open(path, encoding="utf-8").read()
    p = Page()
    p.feed(raw)
    fails = []

    def fail(code, detail=""):
        fails.append("%s%s" % (code, (": " + detail) if detail else ""))

    # 1 h1
    if len(p.h1) != 1:
        fail("h1-count", str(len(p.h1)))
    elif not p.h1[0].strip():
        fail("h1-empty")

    # 2 title + description
    title = p.meta.get("_title", "")
    if not title.strip():
        fail("title-missing")
    desc = p.meta.get("description", "")
    if not desc.strip():
        fail("description-missing")
    elif not ((DESC_LEN_EN[0] if rel.startswith("en/") else DESC_LEN[0]) <= len(desc) <= (DESC_LEN_EN[1] if rel.startswith("en/") else DESC_LEN[1])):
        fail("description-length", str(len(desc)))

    # 3 canonical
    if rel == "index.html":
        expect = BASE
    elif rel == "en/index.html":
        expect = BASE + "en/"
    else:
        expect = BASE + rel
    if not p.canonical:
        fail("canonical-missing")
    elif p.canonical != expect:
        fail("canonical-mismatch", p.canonical)

    # 4 direct answer 40-60 words after h1
    ans_m = re.search(r'<div class="answer">(.*?)</div>', raw, re.S)
    if ans_m:
        # مقياس المالك: الإجابة فقط بلا سؤالها
        _a = re.sub(r'<p class="q">.*?</p>', ' ', ans_m.group(1), flags=re.S)
        ans = words(re.sub(r"<[^>]+>", " ", _a))
    else:
        ans = words(between_h1_and_first_h2(raw))
    lo, hi = ANSWER_EN if rel.startswith("en/") else (40, 60)
    if not (lo <= ans <= hi):
        fail("answer-words", str(ans))

    # 5 h2 count >=5 and numbered
    if len(p.h2) < 5:
        fail("h2-count", str(len(p.h2)))
    numbered = [h for h in p.h2 if re.match(r"^\s*\d+[.)]", h)]
    if len(numbered) < 5:
        fail("h2-numbered", "%d/%d" % (len(numbered), len(p.h2)))

    # 5b title number must equal the count of numbered body sections
    is_article_p = rel.startswith("services/") and rel.count("/") == 2
    if is_article_p and p.h1:
        m_num = re.search(r"[0-9]+|[٠-٩]+", p.h1[0])
        if m_num:
            try:
                claimed = int(m_num.group(0).translate(str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")))
            except Exception:
                claimed = None
            if claimed is not None and claimed != len(numbered):
                fail("title-sections-mismatch", "%d != %d" % (claimed, len(numbered)))

    # 6 comparison table on service pages
    is_service = rel.startswith("services/") and rel.count("/") == 1
    if is_service and "<table" not in raw:
        fail("table-missing")

    # 7 FAQs 3-5 on service pages
    if is_service:
        n = len(re.findall(r'class="faq-item"', raw))
        if not (3 <= n <= 5):
            fail("faq-count", str(n))

    # 8 internal links 3-6 in content
    inner = re.findall(r'<a [^>]*href="([^"]+)"', raw)
    internal = [h for h in inner if h.startswith(BASE) or h.startswith("/")]
    content_links = [h for h in internal if not re.search(r"assets/|\.css|\.js|sitemap", h)]
    # exclude nav/footer duplicates by counting unique targets inside <article>
    art = re.search(r"<article.*?</article>", raw, re.S)
    if art:
        content_links = re.findall(r'<a [^>]*href="([^"]+)"', art.group(0))
        content_links = [h for h in content_links if "assets/" not in h]
    if not (3 <= len(content_links) <= 6):
        fail("internal-links", str(len(content_links)))

    # 9 images alt + weight
    for im in p.imgs:
        if "alt" not in im or not im.get("alt", "").strip():
            fail("img-alt", im.get("src", "?"))
        src = im.get("src", "")
        local = src.replace(BASE, "")
        f = os.path.join(ROOT, local)
        if os.path.exists(f) and os.path.getsize(f) > 300 * 1024:
            fail("img-weight", "%s %dKB" % (local, os.path.getsize(f) // 1024))

    # 10 no price / phone / person name
    visible = " ".join(p.text)
    for w in PRICE_WORDS:
        if w in visible:
            fail("price", w)
    for w in PHONE_FRAGMENTS:
        if w in visible:
            fail("phone", w)
    for w in PERSON_NAMES:
        if w in visible:
            fail("person-name", w)

    # 11 word count: measured inside <article> only (nav/footer excluded)
    art_m = re.search(r"<article.*?</article>", raw, re.S)
    _art = art_m.group(0) if art_m else visible
    _art = re.sub(r"<(script|style).*?</\1>", " ", _art, flags=re.S)
    wc = words(re.sub(r"<[^>]+>", " ", _art))
    is_article = rel.startswith("services/") and rel.count("/") == 2
    if is_service and not (SERVICE_WORDS[0] <= wc <= SERVICE_WORDS[1]):
        fail("word-count", str(wc))
    if is_article and not (850 <= wc <= 1400):
        fail("word-count", str(wc))

    # 12 JSON-LD valid
    for blk in p.jsonld:
        try:
            json.loads(blk)
        except Exception:
            fail("jsonld-invalid")

    allowed = EXEMPT.get(rel, set())
    fails = [f for f in fails if f.split(":")[0] not in allowed]
    if verbose:
        print("  %-52s %s" % (rel, "PASS" if not fails else "FAIL: " + ", ".join(fails)))
    return rel, fails, wc


def main():
    verbose = "--verbose" in sys.argv
    pages = sorted(glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True))
    if not pages:
        print("لا توجد صفحات في", ROOT)
        return 1
    ok, bad = 0, []
    print("hasan-check: %d صفحة\n" % len(pages))
    for path in pages:
        rel, fails, wc = check(path, verbose)
        if fails:
            bad.append((rel, fails, wc))
        else:
            ok += 1
    print("\nالنتيجة: %d ناجحة · %d فاشلة" % (ok, len(bad)))
    if bad:
        print("\nتفاصيل الفشل:")
        for rel, fails, wc in bad:
            print("  - %s (%d كلمة): %s" % (rel, wc, ", ".join(fails)))
        return 1
    print("صفر فشل — الصفحات جاهزة للنشر.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
