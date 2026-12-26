from harness import *
m = program()
ok('8 evenimente extreme', len(m['extreme']) == 8)
ok('coincid cu cele independente de toate', set(m['extreme']) == set(m['universale']))
ok('și de ele însele', all(m['P'](E_ & E_) == m['P'](E_) ** 2 for E_ in m['extreme']))
