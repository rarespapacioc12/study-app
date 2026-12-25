from harness import *
from so import *
W = '2 6 1 5 7 7 7 7 5 1 6 2 3 4 1 2 3 4 4 4 3 4 3 4 4 4 1 3 2 3 4 4 4 3 4 4 4'
def same(s, d):
    o, _ = run(d, *refs(s)); w = [working_set(s, t, d) for t in range(len(refs(s)))]
    check(o.splitlines() == [f't={t + 1} pagina {p} WSS={len(x)} {{{", ".join(map(str, x))}}}' for t, (p, x) in enumerate(zip(refs(s), w))], f'{d} {s}', o); return o
o = same(W, 10); check('t=10 pagina 1 WSS=5 {1, 2, 5, 6, 7}' in o and 't=26 pagina 4 WSS=2 {3, 4}' in o, 'figura', o); ok('figura din curs')
random.seed(12)
for _ in range(200): same([random.randint(0, 6) for _ in range(random.randint(1, 30))], random.randint(1, 12))
ok('200 de șiruri')
for bad in ([], [3], [0, 1]): run(*bad, code=1)
ok('erori')
