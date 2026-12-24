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
E1 = '1 2\n1 4\n2 3\n3 4\n1 5\n2 5\n4 6\n3 6\n'
same('6 8\n0 1\n2 1\n2 0\n0 0\n1 1.5\n1 .5\n' + E1, 'fete: 4 grade: 3 3 5 5 V - E + F = 2', 'slide 12, prima hartă')
same('6 8\n0 1\n2 1\n2 0\n0 0\n1 .8\n1 .3\n' + E1, 'fete: 4 grade: 3 3 4 6 V - E + F = 2', 'slide 12, a doua hartă')
same('8 12\n0 0\n3 0\n3 3\n0 3\n1 1\n2 1\n2 2\n1 2\n1 2\n2 3\n3 4\n4 1\n5 6\n6 7\n7 8\n8 5\n1 5\n2 6\n3 7\n4 8\n', 'fete: 6 grade: 4 4 4 4 4 4 V - E + F = 2', 'cubul')
same('4 3\n0 0\n1 0\n2 1\n1 2\n1 2\n2 3\n2 4\n', 'fete: 1 grade: 6 V - E + F = 2', 'arbore')

random.seed(1)
o = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
inside = lambda q, T: len({o(T[i], T[(i + 1) % 3], q) > 0 for i in range(3)}) == 1
for _ in range(150):
    n = random.randint(1, 9); p, es = planar(n, random.random())
    t = f'{n} {len(es)}\n' + ''.join('%d %d\n' % q for q in p) + ''.join('%d %d\n' % e for e in es); out = run(t).split('\n')
    # referință: numărul de fețe din m - n + 2; fețele triunghiulare se recunosc direct din coordonate
    F = len(es) - n + 2; gr = list(map(int, out[1].split()[1:]))
    check(out[0] == f'fete: {F}' and out[2] == 'V - E + F = 2' and len(gr) == F and sum(gr) == 2 * len(es) and (n < 3 or min(gr) >= 3), 'Euler', t)
    if n >= 4:
        S = {frozenset(e) for e in es}; tri = [T for T in combinations(range(n), 3) if all(frozenset((a + 1, b + 1)) in S for a, b in combinations(T, 2))]
        ins = [[inside(p[v], [p[i] for i in T]) for v in range(n) if v not in T] for T in tri]
        check(gr.count(3) == sum(not any(x) for x in ins) + sum(all(x) for x in ins), 'fețe triunghiulare', t)
print('ok aleator')
