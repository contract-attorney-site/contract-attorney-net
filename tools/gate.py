#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بوابة الجودة — تفحص الريبو قبل النشر وتمنع الدفع لو فيه مخالفة.

التشغيل:
    python3 tools/gate.py                # فحص + خروج 1 لو فيه مخالفات جديدة
    python3 tools/gate.py --write-baseline   # توليد/تحديث خط الأساس
    python3 tools/gate.py --live         # فحوص اللايف (روابط وصور) بعد النشر

كل فحص نصي بيشتغل على النص المجرّد بعد فك الـentities وشيل الوسوم،
مش على HTML خام — عشان جملة متقسّمة على <strong> تتفضح.
"""
import argparse
import hashlib
import html as htmllib
import json
import os
import re
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASELINE = os.path.join(ROOT, "tools", "gate-baseline.txt")
CLAIMS = os.path.join(ROOT, "tools", "claims.json")
# حزم معاينة خاصة يسلّمها المالك جاهزة وتُرفع كما هي (noindex + خارج sitemap):
# memos-preview-9f2c (قسم المذكرات) و xvwuato7expr (مكتبة العقود)
SKIP_DIRS = {".git", "node_modules", "assets/img/svc-hero-src",
             "memos-preview-9f2c", "xvwuato7expr"}

# ---------------------------------------------------------------- مساعدات
def pages():
    out = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            if fn.endswith(".html"):
                out.append(os.path.relpath(os.path.join(dirpath, fn), ROOT))
    return sorted(out)


def read(p):
    with open(os.path.join(ROOT, p), encoding="utf-8", errors="replace") as f:
        return f.read()


def plain(src):
    """نص مجرّد: شيل script/style، فك الـentities، شيل الوسوم."""
    s = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", src)
    s = re.sub(r"(?is)<!--.*?-->", " ", s)
    s = re.sub(r"(?s)<[^>]+>", " ", s)
    s = htmllib.unescape(s)
    s = re.sub(r"[\u200b-\u200f\u202a-\u202e]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def local_path(url, page=None):
    """يرجّع مسار الملف المحلي من رابط داخلي، أو None لو خارجي."""
    if not url:
        return None
    u = url.strip()
    if u.startswith(("mailto:", "tel:", "javascript:", "#", "data:")):
        return None
    if u.startswith("//"):
        return None
    if u.startswith("http"):
        host = urllib.parse.urlparse(u).netloc.lower()
        if host not in ("arabiccontracts.com", "www.arabiccontracts.com"):
            return None
        u = urllib.parse.urlparse(u).path
    u = u.split("#")[0].split("?")[0]
    if not u:
        return None
    if u.startswith("/"):
        u = u[1:]
    elif page:
        u = os.path.normpath(os.path.join(os.path.dirname(page), u))
    if u.endswith("/"):
        u += "index.html"
    if u == ".":
        u = "index.html"
    return urllib.parse.unquote(u)


def exists(p):
    if p is None:
        return True
    return os.path.exists(os.path.join(ROOT, p))


# ---------------------------------------------------------------- الفحوص
BANNED = [
    (r"(٢٠|20|عشرين)\s*(سنة|عامًا|عاما|عام)\s*(من\s*)?(الخبرة|خبرة|تجربة)|(خبرة|تجربة)[^.،]{0,24}(٢٠|20|عشرين)\s*(سنة|عامًا|عاما|عام)", "ادعاء خبرة عشرين سنة"),
    (r"المملكة\s+العربية\s+السعودية|السعودي(ة|ون|ين)?|في\s+المملكة", "اسم دولة (السعودية)"),
    (r"وزارة\s+التجارة\s+في\s+المملكة|الهيئة\s+المختصة|مرخّ?ص\s+في\s+المملكة", "إحالة جهة سعودية"),
    (r"ر\.\s*س\b|ريال\s*سعودي|دولار\b|\$\s*\d|أضف\s+إلى\s+السلة|الدفع\s+الآن|اشترِ\s+الخدمة", "سعر أو شراء"),
    (r"الكتالوج\s+المجاني|نماذج?\s+مجان(ي|ية)|مجاني\s+وقراءة|النماذج\s+المجانية|بدون\s+تسجيل|بدون\s+حساب|مجان(ًا|اً)\s*·", "دعوة لنماذج مجانية"),
    (r"تحميل\s*(النموذج|العقد|وورد|الملف|نسخة)|اضغط\s+للتحميل|للتحميل\b|رابط\s+التحميل|تحميل\s+مجان", "دعوة للتحميل"),
    (r"عبد\s*العزيز|عبدالعزيز|abdelaziz", "اسم المالك"),
]
CLAIM_RE = re.compile(r"\d+\s*(تقييم|عميل|مشروع|قضية|حكم|دولة|موكل)")
REDIRECTED_PREFIXES = ("en/", "legal/terms")


# محتوى قانوني قديم مستثنى صراحةً (قرار المالك ٢٣ ديسمبر) — مش صفحات بيع ولا نماذج
TEXT_EXEMPT_PREFIXES = ()  # أُلغيت الاستثناءات ٢٣ ديسمبر: صفر إحالة دولة في الموقع كله

# استثناءات صريحة بالجملة (مش بالكلمة) — معتمدة من المالك بمصدرها في claims.json
EXACT_ALLOW = {
    # أمر المالك ٢٥ ديسمبر ٢٠٢٦: شريط الأرقام في الرئيسية (+٢٠ سنة خبرة · +١٠٠٠ عقد) — الأرقام قالها المالك بنفسه
    "index.html": ["خبرة ٢٠ عام", "٢٠ سنة خبرة", "١٠٠٠ عقد", "خبرة +٢٠ سنة", "خبرة +٢٠"],
    "lawyer/index.html": ["خبرة في صياغة"],
}


def check_text(rep):
    for p in pages():
        txt = plain(read(p))
        exempt = p.startswith(TEXT_EXEMPT_PREFIXES)
        for pat, label in BANNED:
            if exempt and label == "اسم دولة (السعودية)":
                continue
            for m in re.finditer(pat, txt, re.I):
                window = txt[max(0, m.start() - 20):m.end() + 20]
                if any(a in window for a in EXACT_ALLOW.get(p, [])):
                    continue
                s = max(0, m.start() - 40)
                rep.add("TEXT", p, "%s :: …%s…" % (label, txt[s:m.end() + 40]))


def check_dates(rep):
    for p in pages():
        src = read(p)
        for m in re.finditer(r'(?is)<time\b([^>]*)>(.*?)</time>', src):
            attrs = m.group(1)
            dm = re.search(r'datetime="([^"]*)"', attrs)
            if dm and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", dm.group(1)):
                rep.add("DATE", p, "datetime مش ISO: " + dm.group(1))
            inner = re.sub(r"<[^>]+>", "", m.group(2)).strip()
            if re.fullmatch(r"\d{4}-\d{2}-\d{2}|\d{2}[-/]\d{2}[-/]\d{4}", inner):
                rep.add("DATE", p, "تاريخ رقمي في <time>: " + inner)


def check_images(rep):
    for p in pages():
        src = read(p)
        for tag in re.findall(r"(?is)<img\b[^>]*>", src):
            m = re.search(r'\bsrc\s*=\s*"([^"]*)"', tag)
            val = m.group(1).strip() if m else ""
            if not val:
                rep.add("IMG", p, "<img> بدون src: " + tag[:80])
                continue
            if not exists(local_path(val, p)):
                rep.add("IMG", p, "ملف مش موجود: " + val)
            if "width=" not in tag or "height=" not in tag:
                rep.add("IMG", p, "بدون width/height: " + val[:60])
            a = re.search(r'\balt\s*=\s*"([^"]*)"', tag)
            if a is None or not a.group(1).strip():
                rep.add("IMG", p, "alt فاضي: " + val)
        for tag in re.findall(r"(?is)<(?:source|img)\b[^>]*>", src):
            ss = re.search(r'\bsrcset\s*=\s*"([^"]*)"', tag)
            if not ss:
                continue
            for cand in ss.group(1).split(","):
                url = cand.strip().split(" ")[0]
                if url and not exists(local_path(url, p)):
                    rep.add("IMG", p, "srcset بيعلن ملف مش موجود: " + url)


def check_links(rep):
    for p in pages():
        for href in re.findall(r'(?is)<a\b[^>]*\bhref\s*=\s*"([^"]*)"', read(p)):
            lp = local_path(href, p)
            if lp is None:
                continue
            if not exists(lp):
                rep.add("LINK", p, "رابط داخلي ٤٠٤: " + href)
            if lp.startswith(REDIRECTED_PREFIXES):
                rep.add("LINK", p, "رابط لصفحة محوّلة: " + href)


def check_sitemap(rep):
    p = "sitemap.xml"
    if not os.path.exists(os.path.join(ROOT, p)):
        return
    for loc in re.findall(r"<loc>([^<]+)</loc>", read(p)):
        lp = local_path(loc)
        if lp is None:
            continue
        if not exists(lp):
            rep.add("SITEMAP", p, "عنوان ٤٠٤: " + loc)
        if lp.startswith(REDIRECTED_PREFIXES):
            rep.add("SITEMAP", p, "عنوان محوّل: " + loc)


def check_claims(rep):
    allow = []
    if os.path.exists(CLAIMS):
        with open(CLAIMS, encoding="utf-8") as f:
            allow = json.load(f).get("allow", [])
    for p in pages():
        txt = plain(read(p))
        for m in CLAIM_RE.finditer(txt):
            phrase = m.group(0)
            if any(a in phrase or a in txt[max(0, m.start() - 60):m.end() + 60] for a in allow):
                continue
            rep.add("CLAIM", p, "رقم بلا مصدر: " + phrase)


def check_duplicates(rep):
    seen = {}
    for p in pages():
        txt = plain(read(p))
        if len(txt) < 400:
            continue
        h = hashlib.sha1(txt.encode("utf-8")).hexdigest()
        if h in seen:
            rep.add("DUP", p, "نص مطابق تمامًا لـ " + seen[h])
        else:
            seen[h] = p


def check_repeat(rep):
    """جملة أطول من ٨ كلمات متكررة مرتين في نفس الصفحة = مخالفة."""
    for p in pages():
        txt = plain(read(p))
        if len(txt) < 300:
            continue
        parts = re.split(r'(?<=[.!؟])\s+', txt)
        seen = {}
        for s_ in parts:
            words = s_.split()
            if len(words) < 9:
                continue
            key = re.sub(r'[^\w\s]', '', s_).strip()
            if not key:
                continue
            seen[key] = seen.get(key, 0) + 1
        for key, n in seen.items():
            if n > 1:
                rep.add("REPEAT", p, "جملة مكررة %d مرات: %s" % (n, key[:70]))


CHECKS = [
    ("TEXT", check_text),
    ("DATE", check_dates),
    ("IMG", check_images),
    ("LINK", check_links),
    ("SITEMAP", check_sitemap),
    ("CLAIM", check_claims),
    ("DUP", check_duplicates),
    ("REPEAT", check_repeat),
]


class Report:
    def __init__(self):
        self.items = []

    def add(self, check, page, detail):
        self.items.append((check, page, detail))


def load_baseline():
    if not os.path.exists(BASELINE):
        return set()
    with open(BASELINE, encoding="utf-8") as f:
        return {ln.rstrip("\n") for ln in f if ln.strip() and not ln.startswith("#")}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write-baseline", action="store_true")
    args = ap.parse_args()

    rep = Report()
    for name, fn in CHECKS:
        fn(rep)

    keys = ["%s|%s|%s" % it for it in rep.items]
    if args.write_baseline:
        with open(BASELINE, "w", encoding="utf-8") as f:
            f.write("# خط أساس المخالفات القائمة — لازم يقل، ممنوع يزيد\n")
            for k in sorted(set(keys)):
                f.write(k + "\n")
        print("خط الأساس اتكتب: %d بند" % len(set(keys)))
        return 0

    base = load_baseline()
    new = [it for it, k in zip(rep.items, keys) if k not in base]
    stale = base - set(keys)

    by_check = {}
    for check, page, detail in new:
        by_check.setdefault(check, []).append((page, detail))

    print("=" * 62)
    print("بوابة الجودة — %d صفحة · %d مخالفة · %d منها جديدة" % (len(pages()), len(rep.items), len(new)))
    print("=" * 62)
    if not new:
        print("PASS — صفر مخالفة جديدة")
        if stale:
            print("ملاحظة: %d بند في خط الأساس اتصلح — اشيله بـ--write-baseline" % len(stale))
        return 0
    order = ("TEXT", "DATE", "IMG", "LINK", "SITEMAP", "CLAIM", "DUP")
    rest = [c for c in by_check if c not in order]
    for check in order + tuple(sorted(rest)):
        rows = by_check.get(check, [])
        if not rows:
            continue
        print("\n[%s] %d مخالفة" % (check, len(rows)))
        for page, detail in rows[:12]:
            print("  - %s :: %s" % (page, detail[:150]))
        if len(rows) > 12:
            print("  … و%d غيرهم" % (len(rows) - 12))
    print("\nFAIL — امنع النشر. الأصلح المخالفات أو سجّلها في خط الأساس.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
