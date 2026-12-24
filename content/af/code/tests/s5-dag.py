from harness import *
from af import *

def rand_dag(n, m):
    lab = list(range(1, n + 1)); random.shuffle(lab)
    return [(lab[x - 1], lab[y - 1], random.randint(-5, 9)) for x, y in rand_graph(n, m)]
def txt(n, es): return ' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}>{y}:{c}' for x, y, c in es)

same('9 11 1 7\n1 8 5\n1 9 9\n3 5 7\n3 7 4\n4 3 5\n5 7 5\n6 2 2\n6 3 9\n8 4 8\n8 6 7\n9 4 7\n',
     '1 9 8 6 2 4 3 5 7\n0 14 18 13 25 12 22 5 9\n0 6 4 8 3 8 3 1 1\n1 8 4 3 7')

random.seed(1)
for _ in range(200):
    n = random.randint(1, 7); es = rand_dag(n, random.randint(0, 12)); s, t = random.randint(1, n), random.randint(1, n)
    text = f'{n} {len(es)} {s} {t}\n' + ''.join(f'{x} {y} {c}\n' for x, y, c in es)
    H = g(G(txt(n, es))); H.directed = True; d = dist(H, s) if es else {v: 0 if v == s else inf for v in H.V}
    o, dd, tt, path = [l.split() for l in (run(text).split('\n') + [''] * 4)[:4]]
    o = [int(x) for x in o]; R = {v for v in H.V if d[v] < inf}
    check(set(o) == R and len(o) == len(R) and all(o.index(x) < o.index(y) for x, y, _c in es if x in R), 'sortare', text)
    check(dd == [str(d[v]) for v in H.V], 'distanțe', text)
    for v, p in zip(H.V, map(int, tt)): check(p == 0 if v == s or v not in R else d[p] + H.w[p, v] == d[v], 'tata', text)
    if t in R: p = [int(x) for x in path]; check(p[0] == s and p[-1] == t and cost(H, p) == d[t], 'drum', text)
    else: check(path[:1] == ['nu'], 'fără drum', text)
print('ok aleator')
