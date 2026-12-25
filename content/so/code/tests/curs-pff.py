from harness import *
from so import *
def same(lo, hi, mx, s):
    o, _ = run(lo, hi, mx, *s); s = refs(s)
    for n, x in enumerate(o.splitlines(), 1):
        f = faults(lru(s, n)); r = 100 * f / len(s); check(x == f'{n} cadre: {f} page faults, {r:.1f}%, ' + ('primește un cadru' if r > hi else 'pierde un cadru' if r < lo else 'rămâne așa'), x, o)
    return o
print(same(30, 45, 7, refs('7 0 1 2 0 3 0 4 2 3 0 3 0 3 2 1 2 0 1 7 0 1'))); random.seed(14)
for _ in range(100): same(20, 60, 6, [random.randint(0, 6) for _ in range(random.randint(1, 25))])
ok('decizii PFF')
for bad in ([], [50, 40, 3, 1], [1, 2, 3]): run(*bad, code=1)
ok('erori')
