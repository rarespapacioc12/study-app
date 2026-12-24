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
def good(n, es, out): c = list(map(int, out.split())); return len(c) == n and all(1 <= x <= 6 for x in c) and all(c[a - 1] != c[b - 1] for a, b in es)
GER = [(1, 2), (1, 3), (1, 4), (2, 3), (3, 4), (3, 5), (3, 6), (3, 8), (3, 9), (3, 10), (4, 5), (5, 6), (5, 7), (6, 7), (6, 8), (7, 8), (7, 14), (8, 9), (8, 14), (9, 10), (9, 11), (9, 13), (9, 14), (10, 11), (11, 12), (11, 13), (13, 14)]
check(good(14, GER, run(text(14, GER))), 'harta din slide 7'); print('ok harta din slide 7')
ico = [(1, i) for i in range(2, 7)] + [(12, i) for i in range(7, 12)] + [(i, i + 1 if i < 6 else 2) for i in range(2, 7)] + [(i, i + 1 if i < 11 else 7) for i in range(7, 12)] + [(i, i + 5) for i in range(2, 7)] + [(i, i + 6 if i < 6 else 7) for i in range(2, 7)]
check(len({frozenset(e) for e in ico}) == 30 and good(12, ico, run(text(12, ico))), 'icosaedru'); print('ok icosaedru')
same(text(7, list(combinations(range(1, 8), 2))), 'graful nu este planar', 'K7')

random.seed(1)
for i in range(160):
    n = random.randint(1, 12) if i < 120 else random.randint(20, 32); p, es = planar(n, random.choice([1, 1, random.random()])); random.shuffle(es); q = random.sample(range(1, n + 1), n); es = [(q[a - 1], q[b - 1]) for a, b in es]
    check(good(n, es, run(text(n, es))), 'colorare', text(n, es))
print('ok aleator')
