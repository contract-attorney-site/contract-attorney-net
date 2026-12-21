#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate the illustration set (flat SVG, navy/gold/cream) used across the site."""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src", "assets", "img")
NAVY = "#12263A"
GOLD = "#B08D57"
GOLD2 = "#D9C3A0"
CREAM = "#FAF7F2"
WHITE = "#FFFFFF"

HEAD = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 150" width="200" height="150" '
        'role="img" aria-hidden="true">'
        '<rect width="200" height="150" rx="18" fill="%s"/>' % CREAM)


def doc(x, y, w=54, h=68, lines=3, fold=True):
    s = '<rect x="%d" y="%d" width="%d" height="%d" rx="6" fill="%s" stroke="%s" stroke-width="3"/>' % (
        x, y, w, h, WHITE, NAVY)
    if fold:
        s += '<path d="M%d %d h%d l%d %d v%d h-%d z" fill="%s"/>' % (
            x + w - 16, y, 16, 16, 16, -16, 16, GOLD2)
    for i in range(lines):
        s += '<rect x="%d" y="%d" width="%d" height="4" rx="2" fill="%s"/>' % (
            x + 10, y + 26 + i * 12, w - 26 - (8 if i == lines - 1 else 0), NAVY)
    return s


def seal(cx, cy, r=13):
    return ('<circle cx="%d" cy="%d" r="%d" fill="%s"/>'
            '<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="2"/>'
            '<path d="M%d %d l4 5 l7 -8" stroke="%s" stroke-width="3" fill="none" '
            'stroke-linecap="round" stroke-linejoin="round"/>'
            % (cx, cy, r, GOLD, cx, cy, r - 5, NAVY, cx - 4, cy + 1, NAVY))


ART = {}

ART["hero"] = (
    HEAD +
    # big document
    '<rect x="62" y="30" width="82" height="98" rx="8" fill="%s" stroke="%s" stroke-width="3"/>' % (WHITE, NAVY) +
    '<path d="M120 30 h24 l-24 24 z" fill="%s"/>' % GOLD2 +
    '<rect x="74" y="66" width="58" height="5" rx="2" fill="%s"/>' % NAVY +
    '<rect x="74" y="80" width="58" height="5" rx="2" fill="%s"/>' % NAVY +
    '<rect x="74" y="94" width="38" height="5" rx="2" fill="%s"/>' % NAVY +
    # scales of justice
    '<path d="M52 34 v52" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % NAVY +
    '<path d="M26 40 h52" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % NAVY +
    '<path d="M26 40 l-9 20 h18 z" fill="%s"/>' % GOLD +
    '<path d="M78 40 l-9 20 h18 z" fill="%s"/>' % GOLD +
    '<path d="M38 92 h28" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % NAVY +
    # seal
    '<circle cx="150" cy="112" r="15" fill="%s"/>' % GOLD +
    '<circle cx="150" cy="112" r="10" fill="none" stroke="%s" stroke-width="2"/>' % NAVY +
    '<path d="M146 112 l3 4 l6 -7" stroke="%s" stroke-width="3" fill="none" stroke-linecap="round"/>' % NAVY +
    '</svg>')

ART["drafting-commercial-contracts"] = (
    HEAD + doc(50, 28, 60, 78, 3) +
    '<path d="M126 96 l24 -24 l10 10 l-24 24 l-13 3 z" fill="%s" stroke="%s" stroke-width="3"/>' % (GOLD, NAVY) +
    '<path d="M126 96 l10 10" stroke="%s" stroke-width="2"/>' % NAVY +
    '</svg>')

ART["employment-contracts"] = (
    HEAD +
    '<rect x="46" y="56" width="66" height="48" rx="8" fill="%s" stroke="%s" stroke-width="3"/>' % (GOLD, NAVY) +
    '<path d="M70 56 v-10 a8 8 0 0 1 8 -8 h10 a8 8 0 0 1 8 8 v10" fill="none" stroke="%s" stroke-width="3"/>' % NAVY +
    '<rect x="118" y="34" width="42" height="52" rx="6" fill="%s" stroke="%s" stroke-width="3"/>' % (WHITE, NAVY) +
    '<circle cx="139" cy="52" r="9" fill="%s"/>' % GOLD2 +
    '<rect x="128" y="66" width="22" height="4" rx="2" fill="%s"/>' % NAVY +
    '<rect x="132" y="74" width="14" height="4" rx="2" fill="%s"/>' % NAVY +
    '</svg>')

ART["websites-apps-contracts"] = (
    HEAD +
    '<rect x="34" y="34" width="92" height="66" rx="8" fill="%s" stroke="%s" stroke-width="3"/>' % (WHITE, NAVY) +
    '<path d="M34 50 h92" stroke="%s" stroke-width="3"/>' % NAVY +
    '<circle cx="46" cy="42" r="3" fill="%s"/><circle cx="56" cy="42" r="3" fill="%s"/>' % (GOLD, GOLD) +
    '<rect x="46" y="60" width="42" height="5" rx="2" fill="%s"/>' % NAVY +
    '<rect x="46" y="72" width="60" height="5" rx="2" fill="%s"/>' % GOLD2 +
    '<rect x="130" y="62" width="34" height="56" rx="7" fill="%s" stroke="%s" stroke-width="3"/>' % (WHITE, NAVY) +
    '<rect x="140" y="74" width="14" height="4" rx="2" fill="%s"/>' % NAVY +
    '<rect x="140" y="84" width="14" height="4" rx="2" fill="%s"/>' % GOLD +
    '</svg>')

ART["website-programming-contract"] = (
    HEAD +
    '<rect x="32" y="38" width="136" height="80" rx="9" fill="%s" stroke="%s" stroke-width="3"/>' % (NAVY, NAVY) +
    '<path d="M74 66 l-14 12 l14 12" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>' % GOLD +
    '<path d="M126 66 l14 12 l-14 12" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>' % GOLD +
    '<path d="M108 60 l-16 40" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % CREAM +
    '<rect x="44" y="48" width="30" height="4" rx="2" fill="%s"/>' % GOLD2 +
    '</svg>')

ART["legal-correspondence"] = (
    HEAD +
    '<rect x="40" y="44" width="120" height="76" rx="8" fill="%s" stroke="%s" stroke-width="3"/>' % (WHITE, NAVY) +
    '<path d="M40 52 l60 42 l60 -42" fill="none" stroke="%s" stroke-width="4" stroke-linejoin="round"/>' % NAVY +
    '<path d="M40 116 l34 -28 M160 116 l-34 -28" stroke="%s" stroke-width="3"/>' % GOLD2 +
    '<circle cx="100" cy="96" r="11" fill="%s"/>' % GOLD +
    '</svg>')

ART["mou"] = (
    HEAD + doc(34, 34, 52, 66, 3) + doc(112, 52, 52, 66, 3) +
    '<path d="M88 84 h22" stroke="%s" stroke-width="4" stroke-dasharray="5 5"/>' % GOLD +
    '<circle cx="99" cy="84" r="9" fill="%s" stroke="%s" stroke-width="2"/>' % (GOLD2, NAVY) +
    '</svg>')

ART["marketing-contracts"] = (
    HEAD +
    '<path d="M56 66 l52 -26 v70 l-52 -26 z" fill="%s" stroke="%s" stroke-width="3"/>' % (GOLD, NAVY) +
    '<rect x="38" y="62" width="20" height="30" rx="4" fill="%s" stroke="%s" stroke-width="3"/>' % (WHITE, NAVY) +
    '<path d="M124 54 q16 20 0 40" fill="none" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % NAVY +
    '<path d="M140 44 q26 32 0 62" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % GOLD +
    '</svg>')

ART["supply-contracts"] = (
    HEAD +
    '<rect x="30" y="70" width="60" height="46" rx="5" fill="%s" stroke="%s" stroke-width="3"/>' % (WHITE, NAVY) +
    '<rect x="60" y="52" width="46" height="34" rx="5" fill="%s" stroke="%s" stroke-width="3"/>' % (GOLD2, NAVY) +
    '<path d="M110 84 h26 l16 18 v14 h-42 z" fill="%s" stroke="%s" stroke-width="3"/>' % (GOLD, NAVY) +
    '<circle cx="66" cy="120" r="8" fill="%s"/><circle cx="132" cy="120" r="8" fill="%s"/>' % (NAVY, NAVY) +
    '</svg>')

ART["management-contracts"] = (
    HEAD +
    '<rect x="86" y="30" width="30" height="26" rx="5" fill="%s" stroke="%s" stroke-width="3"/>' % (GOLD, NAVY) +
    '<rect x="44" y="94" width="30" height="26" rx="5" fill="%s" stroke="%s" stroke-width="3"/>' % (WHITE, NAVY) +
    '<rect x="126" y="94" width="30" height="26" rx="5" fill="%s" stroke="%s" stroke-width="3"/>' % (WHITE, NAVY) +
    '<path d="M101 56 v20 h-42 v18 M101 76 h41 v18" fill="none" stroke="%s" stroke-width="3"/>' % NAVY +
    '</svg>')

ART["maintenance-contracts"] = (
    HEAD +
    '<path d="M120 44 a22 22 0 0 0 -18 34 l-28 28 l12 12 l28 -28 a22 22 0 0 0 34 -18 l-16 12 l-14 -14 z" '
    'fill="%s" stroke="%s" stroke-width="3"/>' % (GOLD, NAVY) +
    '<circle cx="60" cy="106" r="16" fill="none" stroke="%s" stroke-width="4"/>' % NAVY +
    '<circle cx="60" cy="106" r="5" fill="%s"/>' % NAVY +
    '</svg>')

ART["social-media-management"] = (
    HEAD +
    '<rect x="66" y="26" width="68" height="100" rx="12" fill="%s" stroke="%s" stroke-width="3"/>' % (WHITE, NAVY) +
    '<path d="M92 36 h16" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % NAVY +
    '<circle cx="84" cy="60" r="8" fill="%s"/><circle cx="100" cy="60" r="8" fill="%s"/>' % (GOLD2, GOLD) +
    '<circle cx="116" cy="60" r="8" fill="%s"/>' % GOLD2 +
    '<circle cx="84" cy="82" r="8" fill="%s"/><circle cx="100" cy="82" r="8" fill="%s"/>' % (GOLD, GOLD2) +
    '<circle cx="116" cy="82" r="8" fill="%s"/>' % GOLD2 +
    '<path d="M84 108 h32" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % NAVY +
    '</svg>')

ART["nda"] = (
    HEAD +
    '<rect x="62" y="60" width="76" height="62" rx="8" fill="%s" stroke="%s" stroke-width="3"/>' % (GOLD, NAVY) +
    '<path d="M84 60 v-12 a16 16 0 0 1 32 0 v12" fill="none" stroke="%s" stroke-width="5"/>' % NAVY +
    '<circle cx="100" cy="88" r="8" fill="%s"/>' % NAVY +
    '<path d="M100 96 v12" stroke="%s" stroke-width="5" stroke-linecap="round"/>' % NAVY +
    '</svg>')

ART["brokerage-contracts"] = (
    HEAD +
    '<path d="M36 92 l26 -22 l18 14 l18 -14 l26 22" fill="none" stroke="%s" stroke-width="6" stroke-linecap="round"/>' % GOLD +
    '<circle cx="62" cy="62" r="14" fill="%s" stroke="%s" stroke-width="3"/>' % (WHITE, NAVY) +
    '<circle cx="138" cy="62" r="14" fill="%s" stroke="%s" stroke-width="3"/>' % (WHITE, NAVY) +
    '<path d="M118 118 h44 M140 108 v20" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % NAVY +
    '</svg>')

ART["cooperation-agreement"] = (
    HEAD +
    '<rect x="34" y="62" width="46" height="66" rx="5" fill="%s" stroke="%s" stroke-width="3"/>' % (WHITE, NAVY) +
    '<rect x="120" y="62" width="46" height="66" rx="5" fill="%s" stroke="%s" stroke-width="3"/>' % (WHITE, NAVY) +
    '<path d="M46 78 h22 M46 90 h22 M132 78 h22 M132 90 h22" stroke="%s" stroke-width="4"/>' % GOLD2 +
    '<path d="M80 94 q20 -20 40 0" fill="none" stroke="%s" stroke-width="4" stroke-dasharray="6 5"/>' % NAVY +
    '<circle cx="100" cy="80" r="10" fill="%s" stroke="%s" stroke-width="3"/>' % (GOLD, NAVY) +
    '</svg>')

ART["contract-review"] = (
    HEAD + doc(40, 32, 62, 84, 4) +
    '<circle cx="126" cy="92" r="24" fill="none" stroke="%s" stroke-width="5"/>' % GOLD +
    '<path d="M143 109 l18 18" stroke="%s" stroke-width="6" stroke-linecap="round"/>' % NAVY +
    '<path d="M116 92 l8 8 l14 -16" fill="none" stroke="%s" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>' % NAVY +
    '</svg>')

ART["services-contracts"] = (
    HEAD +
    '<rect x="58" y="30" width="84" height="98" rx="8" fill="%s" stroke="%s" stroke-width="3"/>' % (WHITE, NAVY) +
    '<rect x="84" y="24" width="32" height="14" rx="5" fill="%s" stroke="%s" stroke-width="3"/>' % (GOLD, NAVY) +
    '<path d="M72 62 l6 6 l10 -12 M72 84 l6 6 l10 -12" fill="none" stroke="%s" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>' % NAVY +
    '<rect x="96" y="62" width="34" height="4" rx="2" fill="%s"/>' % NAVY +
    '<rect x="96" y="84" width="34" height="4" rx="2" fill="%s"/>' % GOLD2 +
    '<rect x="72" y="106" width="58" height="4" rx="2" fill="%s"/>' % GOLD2 +
    '</svg>')

ART["legal-consultation"] = (
    HEAD +
    '<path d="M34 40 h74 a8 8 0 0 1 8 8 v30 a8 8 0 0 1 -8 8 h-46 l-16 14 v-14 h-12 a8 8 0 0 1 -8 -8 v-30 a8 8 0 0 1 8 -8 z" '
    'fill="%s" stroke="%s" stroke-width="3"/>' % (WHITE, NAVY) +
    '<path d="M52 56 h40 M52 68 h28" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % GOLD +
    '<path d="M124 74 h42 a7 7 0 0 1 7 7 v26 a7 7 0 0 1 -7 7 h-20 l-12 11 v-11 h-10 a7 7 0 0 1 -7 -7 v-26 a7 7 0 0 1 7 -7 z" '
    'fill="%s" stroke="%s" stroke-width="3"/>' % (GOLD2, NAVY) +
    '</svg>')

ART["about"] = (
    HEAD +
    '<rect x="34" y="58" width="58" height="70" rx="5" fill="%s" stroke="%s" stroke-width="3"/>' % (WHITE, NAVY) +
    '<path d="M34 58 l29 -20 l29 20" fill="%s" stroke="%s" stroke-width="3"/>' % (GOLD2, NAVY) +
    '<rect x="48" y="76" width="12" height="12" fill="%s"/><rect x="68" y="76" width="12" height="12" fill="%s"/>' % (NAVY, NAVY) +
    '<rect x="48" y="98" width="12" height="12" fill="%s"/><rect x="68" y="98" width="12" height="12" fill="%s"/>' % (NAVY, NAVY) +
    '<rect x="108" y="72" width="58" height="56" rx="5" fill="%s" stroke="%s" stroke-width="3"/>' % (GOLD, NAVY) +
    '<path d="M120 88 h34 M120 100 h34 M120 112 h20" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % NAVY +
    '</svg>')

ART["services"] = (
    HEAD +
    '<rect x="30" y="30" width="64" height="44" rx="6" fill="%s" stroke="%s" stroke-width="3"/>' % (WHITE, NAVY) +
    '<rect x="104" y="30" width="64" height="44" rx="6" fill="%s" stroke="%s" stroke-width="3"/>' % (GOLD2, NAVY) +
    '<rect x="30" y="82" width="64" height="44" rx="6" fill="%s" stroke="%s" stroke-width="3"/>' % (GOLD2, NAVY) +
    '<rect x="104" y="82" width="64" height="44" rx="6" fill="%s" stroke="%s" stroke-width="3"/>' % (WHITE, NAVY) +
    '<path d="M42 46 h30 M42 56 h20 M116 46 h30 M116 56 h20 M42 98 h30 M42 108 h20 M116 98 h30 M116 108 h20" '
    'stroke="%s" stroke-width="4" stroke-linecap="round"/>' % NAVY +
    '</svg>')

ART["contact"] = (
    HEAD +
    '<path d="M58 34 h84 a10 10 0 0 1 10 10 v56 a10 10 0 0 1 -10 10 h-50 l-24 20 v-20 h-10 a10 10 0 0 1 -10 -10 v-56 a10 10 0 0 1 10 -10 z" '
    'fill="%s" stroke="%s" stroke-width="3"/>' % (WHITE, NAVY) +
    '<path d="M100 52 a18 18 0 0 0 -18 18 c0 14 18 30 18 30 s18 -16 18 -30 a18 18 0 0 0 -18 -18 z" fill="%s"/>' % GOLD +
    '<circle cx="100" cy="70" r="6" fill="%s"/>' % NAVY +
    '</svg>')


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, svg in ART.items():
        with open(os.path.join(OUT, "art-%s.svg" % name), "w", encoding="utf-8") as f:
            f.write(svg)
    print("wrote %d illustrations" % len(ART))


if __name__ == "__main__":
    main()
