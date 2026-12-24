from harness import *
from af import *
def text(n, es, *extra):
    return ' '.join(map(str, [n, len(es), *extra])) + '\n' + ''.join(f'{x} {y} {c}\n' for x, y, c in es)
def G_(n, es): return ' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}-{y}:{c}' for x, y, c in es)
G6 = [(4,6,2),(2,4,3),(2,6,5),(3,5,8),(3,6,9),(2,5,10),(1,3,11),(1,2,15),(5,6,20)]

same(text(6, G6, 1), """1: - 15/1 11/1 inf/0 inf/0 inf/0
3: - 15/1 - inf/0 8/3 9/3
5: - 10/5 - inf/0 - 9/3
6: - 5/6 - 2/6 - -
4: - 3/4 - - - -
2: - - - - - -
33""")

random.seed(1)
for _ in range(150):
    n = random.randint(1, 6)
    es = rand_graph(n, random.randint(0, 9), weights=(-5, 9), connected=True)
    s = random.randint(1, n); t = text(n, es, s); L = run(t).strip().split('\n'); g0 = G(G_(n, es), False)
    check(int(L[-1]) == mst_cost(g0), 'cost', t); sel = set()
    for l in L[:-1]:   # etichetele, din definiție: muchia minimă spre un vârf selectat
        u, *et = l.split(); sel.add(int(u[:-1]))
        for v in range(1, n + 1):
            w = min((g0.w[v, x] for x in g0.adj[v] if x in sel), default=inf); e = et[v - 1]
            check(e == '-' if v in sel else e == 'inf/0' if w == inf else int(e.split('/')[0]) == w == g0.w[v, int(e.split('/')[1])] and int(e.split('/')[1]) in sel, 'etichete', t)
print('ok aleator')
