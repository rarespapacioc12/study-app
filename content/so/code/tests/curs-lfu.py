from harness import *
from so import *
def model(s, n, sg):
    fr, c, a, out = [None] * n, [0] * n, [0] * n, []
    for i, p in enumerate(s):
        f = p not in fr
        if f:
            k = fr.index(None) if None in fr else min(range(n), key=lambda k: (sg * c[k], a[k])); fr[k], c[k], a[k] = p, 0, i
        c[fr.index(p)] += 1; out.append(f'{p}: ' + ' '.join('-' if q is None else f'{q}({x})' for q, x in zip(fr, c)) + (' PF' if f else ''))
    return out
random.seed(7)
for t in range(200):
    s = [random.randint(0, 6) for _ in range(random.randint(1, 25))] if t else refs('7,0,1,2,0,3,0,4,2,3,0,3,0,3,2,1,2,0,1,7,0,1'); n = random.randint(1, 5) if t else 3
    for w, sg in (('lfu', 1), ('mfu', -1)):
        o, _ = run(w, n, *s); m = model(s, n, sg); check(o.splitlines() == m + [f'page faults: {sum(x.endswith("PF") for x in m)}'], f'{w} {n} {s}', o)
ok('LFU și MFU pe 200 de șiruri')
for bad in ([], ['lru', 3, 1], ['lfu', 0, 1], ['lfu', 3, 'x']): run(*bad, code=1)
ok('erori')
