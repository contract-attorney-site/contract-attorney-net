# -*- coding: utf-8 -*-
"""موبايل: شرائح التصنيف تلتف بدل ما تتقطع."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fp = os.path.join(ROOT, 'assets', 'mobile-fixes-v2.css')
c = open(fp, encoding='utf-8').read()
if 'MOBILE-CHIPS' not in c:
    c += ('\n/* MOBILE-CHIPS: شرائح التصنيف تلتف لسطرين بدل القطع */\n'
          '@media(max-width:640px){\n'
          '  .cl-hero .cl-meta,.cl-findex .cl-searchrow,.cl-chips,.cl-chiprow{'
          'flex-wrap:wrap!important;overflow:visible!important;white-space:normal!important;'
          'row-gap:6px!important;padding-inline:0!important}\n'
          '  .cl-hero .cl-chip,.cl-findex .cl-chip,.cl-chip{flex:0 1 auto!important;max-width:100%}\n'
          '}\n')
    open(fp, 'w', encoding='utf-8').write(c)
    print('mobile chips rule added')
