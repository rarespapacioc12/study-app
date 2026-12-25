from harness import *
from so import *
S = '7 0 1 2 0 3 0 4 2 3 0 3 0 3 2 1 2 0 1 7 0 1'
def same(s, n):
    o, _ = run(n, *refs(s)); h = clock(s, n); l = o.splitlines(); bits, hand = [0] * n, 0
    check(l[-1] == f'page faults: {faults(h)}', 'total', o); prev = [None] * n
    for (p, fr, f), x in zip(h, l):
        if f:
            k = next(i for i in range(n) if fr[i] != prev[i])
            while hand != k or bits[hand]: check(bits[hand] == 1, 'bitul sărit era 1', o); bits[hand] = 0; hand = (hand + 1) % n
            bits[k] = 1; hand = (k + 1) % n
        else: bits[fr.index(p)] = 1
        check(x == f'{p}: ' + ' '.join('-' if q is None else f'{q}/{b}' for q, b in zip(fr, bits)) + f' ac={hand + 1}' + (' PF' if f else ''), 'pas', x); prev = fr
same(S, 3); check(faults(clock(S, 3)) == 14, '14'); ok('șirul din curs')
random.seed(4)
for _ in range(300): same([random.randint(0, 7) for _ in range(random.randint(1, 25))], random.randint(1, 6))
ok('300 de șiruri aleatoare')
for bad in ([], [3], [0, 1]): run(*bad, code=1)
ok('erori')
