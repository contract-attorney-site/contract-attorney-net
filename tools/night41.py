# -*- coding: utf-8 -*-
"""موبايل: شرائح التصنيف/الفلاتر تلتف + إزالة قناع القطع."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fp = os.path.join(ROOT, 'assets', 'mobile-fixes-v2.css')
c = open(fp, encoding='utf-8').read()
c = c.replace('/* MOBILE-CHIPS: شرائح التصنيف تلتف لسطرين بدل القطع */', '')
if 'MOBILE-CHIPS-2' not in c:
    c += ('\n/* MOBILE-CHIPS-2: التفاف الشرائح وإلغاء قناع القطع على الموبايل */\n'
          '@media(max-width:640px){\n'
          '  html body .cl-hero .cl-meta,\n'
          '  html body .cl-filters,\n'
          '  html body .cl-chips,\n'
          '  html body .cl-chiprow,\n'
          '  html body .cl-searchrow{flex-wrap:wrap!important;overflow:visible!important;'
          'overflow-x:visible!important;white-space:normal!important;row-gap:7px!important;'
          '-webkit-mask-image:none!important;mask-image:none!important;padding-inline:0!important}\n'
          '  html body .cl-chip,html body .cl-filters a,html body .cl-hero .cl-chip{'
          'flex:0 1 auto!important;max-width:100%}\n'
          '}\n')
    open(fp, 'w', encoding='utf-8').write(c)
    print('rule v2 added')
