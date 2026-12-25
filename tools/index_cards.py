# -*- coding: utf-8 -*-
"""إضافة كروت صفحتي «عقد بيع» و«عقد إيجار سكني» إلى فهرس الخدمات."""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX = os.path.join(ROOT, 'services', 'index.html')

CARD_SALE = ('<a class="card" href="https://arabiccontracts.com/services/sale-contract.html">'
 '<span class="card-ic" aria-hidden="true" style="display:flex;align-items:center;justify-content:center;width:100%;height:150px;margin-bottom:10px;color:#B08D57">'
 '<svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'
 '<g stroke="#B08D57" stroke-width="1.6"><path d="M4.2 9.6h15.6v9.8H4.2z"/><path d="M4.2 9.6 6 4.6h12l1.8 5"/><path d="M9.4 13.6h5.2"/></g>'
 '<g stroke="#12263A" stroke-width="1.6" opacity=".6"><path d="M8.2 16.6h2.2M13.6 16.6h2.2"/></g></svg></span>'
 'عقد بيع</span><span class="card-d">صياغة ومراجعة تعاقدية عن بُعد.</span></a>')

CARD_LEASE = ('<a class="card" href="https://arabiccontracts.com/services/residential-lease.html">'
 '<span class="card-ic" aria-hidden="true" style="display:flex;align-items:center;justify-content:center;width:100%;height:150px;margin-bottom:10px;color:#B08D57">'
 '<svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'
 '<g stroke="#B08D57" stroke-width="1.6"><path d="M3.4 11.4 12 4.2l8.6 7.2"/><path d="M5.6 10.4v9.4h12.8v-9.4"/></g>'
 '<g stroke="#12263A" stroke-width="1.6" opacity=".6"><path d="M10.2 19.8v-5.2h3.6v5.2"/></g></svg></span>'
 'عقد إيجار سكني</span><span class="card-d">صياغة ومراجعة تعاقدية عن بُعد.</span></a>')


def main():
    s = open(IDX, encoding='utf-8').read()
    added = 0
    if 'services/sale-contract.html' not in s:
        i = s.find('services/commercial-lease.html')
        j = s.find('</a>', i) + 4
        s = s[:j] + CARD_SALE + s[j:]
        added += 1
    if 'services/residential-lease.html' not in s:
        i = s.find('services/sale-contract.html')
        j = s.find('</a>', i) + 4
        s = s[:j] + CARD_LEASE + s[j:]
        added += 1
    if added:
        open(IDX, 'w', encoding='utf-8').write(s)
    print('cards_added=%d' % added)


if __name__ == '__main__':
    main()
