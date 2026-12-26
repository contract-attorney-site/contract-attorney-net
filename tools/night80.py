# -*- coding: utf-8 -*-
"""night80 — أمر المالك ٢٦ ديسمبر: شريط الأرقام على الموبايل شبكة ٢×٢ مستوية."""
CSS = """
@media (max-width:640px){
  .stats-grid{display:grid;grid-template-columns:repeat(2,1fr);grid-auto-rows:1fr;gap:0}
  .stat-item{border-left:1px solid var(--border-color);border-bottom:1px solid var(--border-color)}
  .stat-item:nth-child(2n){border-left:none}
  .stat-item:nth-child(n+3){border-bottom:none}
  .stat-item:last-child{grid-column:auto;border-bottom:none}
}
"""
p = 'index.html'
s = open(p, encoding='utf-8').read()
if 'شبكة ٢×٢ مستوية' in s:
    print('already applied'); raise SystemExit
pos = s.rfind('</style>')
open(p, 'w', encoding='utf-8').write(s[:pos] + CSS + s[pos:])
print('inserted at', pos)
