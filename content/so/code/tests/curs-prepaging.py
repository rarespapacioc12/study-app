from harness import *
from so import *
o, _ = run(100, 0.3, 1, 1); check('evitate: 30, câștig 30' in o and 'inutile: 70, risipă 70' in o and 'prag alfa: 0.5, prepaging pierde' in o, 'egal', o)
o, _ = run(100, 0.3, 8, 2); check('câștig 240' in o and 'risipă 140' in o and 'prag alfa: 0.2, prepaging câștigă' in o, 'costuri diferite', o); ok('exemplele')
for a in range(0, 11):
    for cf, ci in ((1, 1), (3, 1), (1, 4)):
        o, _ = run(50, a / 10, cf, ci); d = Fraction(a, 10) * cf - (1 - Fraction(a, 10)) * ci; check(('câștigă' if d > 0 else 'pierde' if d < 0 else 'egalitate') in o, f'{a} {cf} {ci}', o)
ok('decizia')
for bad in ([], [100, 2, 1, 1], [100, 0.5, 0, 0]): run(*bad, code=1)
ok('erori')
