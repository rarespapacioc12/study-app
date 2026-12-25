from harness import *
from so import *
def same(s, m):
    o, _ = run(m, *refs(s)); l = o.splitlines()[1:]; last = inf
    for n, x in enumerate(l, 1):
        f = faults(fifo(s, n)); check(x.split('  ')[0] == f'{n} {f} {faults(lru(s, n))} {faults(opt(s, n))} {faults(clock(s, n))}' and ('Belady' in x) == (f > last), f'{s} {n}', o); last = f
    return o
o = same('1 2 3 4 1 2 5 1 2 3 4 5', 7); check('4 10 8 6 10  anomalia' in o, 'Belady', o); ok('șirul lui Belady')
same('7 0 1 2 0 3 0 4 2 3 0 3 0 3 2 1 2 0 1 7 0 1', 7); same('2 3 2 1 5 2 4 5 3 2 5 2', 5); random.seed(5)
for _ in range(200): same([random.randint(0, 6) for _ in range(random.randint(1, 25))], 6)
ok('200 de șiruri aleatoare')
for bad in ([], [3], [0, 1]): run(*bad, code=1)
ok('erori')
