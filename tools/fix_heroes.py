# -*- coding: utf-8 -*-
"""استبدال صور الهيرو التي فيها أيادي/أشخاص بصور نظيفة (أمر المالك ٢٥ ديسمبر ٢٠٢٦)."""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MAP = {
    'services/sale-contract.html': ('assets/img/signing.webp', 'assets/img/svc-hero/sale-contract.webp'),
    'services/brokerage-contracts.html': ('svc-hero/brokerage-contracts.webp', 'svc-hero/brokerage-contracts-v2.webp'),
    'services/mou.html': ('svc-hero/mou.webp', 'svc-hero/mou-v2.webp'),
    'services/drafting-commercial-contracts.html': ('svc-hero/drafting-commercial-contracts.webp', 'svc-hero/drafting-commercial-contracts-v2.webp'),
}


def main():
    changed = 0
    for rel, (old, new) in MAP.items():
        p = os.path.join(ROOT, rel)
        if not os.path.exists(p):
            print('missing', rel)
            continue
        s = open(p, encoding='utf-8').read()
        if new in s:
            continue
        m = re.search(r'(<figure class="svc-hero">\s*<img src="[^"]*?)' + re.escape(old), s)
        if not m:
            print('pattern not found', rel)
            continue
        s = s[:m.start()] + m.group(1) + new + s[m.end():]
        open(p, 'w', encoding='utf-8').write(s)
        changed += 1
        print('updated', rel)
    print('pages_updated=%d' % changed)


if __name__ == '__main__':
    main()
