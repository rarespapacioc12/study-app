from harness import *
from af import *
def text(n, es, *extra):
    return ' '.join(map(str, [n, len(es), *extra])) + '\n' + ''.join(f'{x} {y} {c}\n' for x, y, c in es)
def G_(n, es): return ' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}-{y}:{c}' for x, y, c in es)
G6 = [(4,6,2),(2,4,3),(2,6,5),(3,5,8),(3,6,9),(2,5,10),(1,3,11),(1,2,15),(5,6,20)]

same(text(6, G6), """4 6 2 DA 1 2 3 4 5 4
2 4 3 DA 1 2 3 2 5 2
2 6 5 NU
3 5 8 DA 1 2 3 2 3 2
3 6 9 DA 1 3 3 3 3 3
2 5 10 NU
1 3 11 DA 1 1 1 1 1 1
33""")

random.seed(1)
for _ in range(150):
    n = random.randint(1, 6)
    es = rand_graph(n, random.randint(0, 9), weights=(-5, 9), connected=True)
    t = text(n, es); L = run(t).split('\n'); g0 = G(G_(n, es), False)
    check(int(L[-2]) == mst_cost(g0), 'cost', t)
    ales = []
    for l in L[:-2]:
        x, y, c, da, *r = l.split(); x, y = int(x), int(y); comp = components(G(G_(n, ales), False))
        check((da == 'DA') == all(not {x, y} <= set(k) for k in comp), 'decizie', t)
        if da == 'DA':
            ales.append((x, y, int(c))); comp = components(G(G_(n, ales), False))
            check(sorted(sorted(i + 1 for i in range(n) if r[i] == q) for q in set(r)) == sorted(comp), 'vectorul r', t)
print('ok aleator')
