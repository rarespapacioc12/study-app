from harness import *
from af import *

def planar(n, density):
    """Graf planar conex aleator: puncte în poziție generală, segmente care nu se taie."""
    def o(a, b, c): return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    while True:
        p = [(random.randint(0, 9999), random.randint(0, 9999)) for _ in range(n)]
        if len(set(p)) == n and all(o(*t) for t in combinations(p, 3)): break
    cross = lambda a, b, c, d: not {a, b} & {c, d} and o(p[a], p[b], p[c]) * o(p[a], p[b], p[d]) < 0 and o(p[c], p[d], p[a]) * o(p[c], p[d], p[b]) < 0
    pairs = list(combinations(range(n), 2)); random.shuffle(pairs)
    es, comp, keep = [], list(range(n)), []
    for a, b in pairs:   # toate segmentele posibile dau o triangulare; păstrăm un arbore parțial și o parte din rest
        if not any(cross(a, b, c, d) for c, d in es): es.append((a, b))
    for a, b in es:
        if comp[a] != comp[b]: comp = [comp[a] if x == comp[b] else x for x in comp]; keep.append((a, b))
        elif random.random() < density: keep.append((a, b))
    return p, [(a + 1, b + 1) for a, b in keep]
def text(n, es): return f'{n} {len(es)}\n' + ''.join('%d %d\n' % e for e in es)
same(text(5, list(combinations(range(1, 6), 2))), 'm = 10, limita = 9 sigur neplanar', 'K5')
same(text(6, [(a, b) for a in (1, 2, 3) for b in (4, 5, 6)]), 'm = 9, limita = 8 (bipartit) sigur neplanar', 'K3,3')
same(text(4, list(combinations(range(1, 5), 2))), 'm = 6, limita = 6 nu putem decide', 'K4')

random.seed(1)
for _ in range(120):   # niciun graf planar nu este respins
    n = random.randint(3, 10); p, es = planar(n, random.choice([1, random.random()])); check('nu putem decide' in run(text(n, es)), 'planar respins', text(n, es))
for _ in range(120):   # limita, pe grafuri oarecare
    n = random.randint(3, 7); es = rand_graph(n, random.randint(0, 21), connected=True)
    if random.random() < .4: es = [e for e in es if (e[0] + e[1]) % 2]
    b = bipartite(' '.join([str(v) for v in range(1, n + 1)] + [f'{x}-{y}' for x, y in es])); L = 2 * n - 4 if b else 3 * n - 6
    out = run(text(n, es)); check(f'limita = {L}' in out and ('bipartit' in out) == b and ('sigur' in out) == (len(es) > L), 'limită', text(n, es))
print('ok aleator')
