from harness import *
from so import *
def cere(h, m, *r):
    o, _ = run(h, m, *r); v = float(re.search(r'EAT = (\S+)', o)[1]); check(abs(v - eat(h, m, *r)) < 1e-3 * m, 'eat', (h, m, r, o)); return o
check(cere(.8, 10) == 'hit: 10 ns, miss: 20 ns\nEAT = 12 ns, încetinire 20%\n', 'C9:34')
check('EAT = 10.1 ns, încetinire 1%' in cere(.99, 10), 'C9:34')
check('EAT = 14 ns, încetinire 40%' in cere(.8, 10, 2), 'cu TLB')
check('hit: 102 ns, miss: 202 ns\nEAT = 107 ns, încetinire 7%' in cere(.95, 100, 2), 'date noi')
check('EAT = 105 ns' in cere(.97, 100, 2), 'rata minimă')
for n, v in ((1, 102), (2, 104), (3, 106), (4, 108)): check(f'EAT = {v} ns, încetinire {v - 100}%' in cere(.98, 100, 0, n), n)
for _ in range(40): cere(random.randint(0, 100) / 100, random.randint(1, 200), random.randint(0, 20), random.randint(1, 4))
run(code=1); run(1.2, 10, code=1)
ok('EAT, la fel ca so.py')
