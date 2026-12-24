from harness import *
from af import *
def text(n, es, *extra):
    return ' '.join(map(str, [n, len(es), *extra])) + '\n' + ''.join(f'{x} {y} {c}\n' for x, y, c in es)
def G_(n, es): return ' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}-{y}:{c}' for x, y, c in es)
G6 = [(4,6,2),(2,4,3),(2,6,5),(3,5,8),(3,6,9),(2,5,10),(1,3,11),(1,2,15),(5,6,20)]

same(text(6, G6, 1), '33 2 4 3 1 4 6 5 3 6 3')

random.seed(1)
for _ in range(150):
    n = random.randint(1, 6)
    es = rand_graph(n, random.randint(0, 9), weights=(-5, 9), connected=True)
    s = random.randint(1, n); t = text(n, es, s); o = list(map(int, run(t).split())); g0 = G(G_(n, es), False); arb = list(zip(o[1::2], o[2::2]))
    check(o[0] == mst_cost(g0) == sum(g0.w[e] for e in arb) and len(arb) == n - 1, 'cost', t)
    check(len(components(G(G_(n, [(x, y, 1) for x, y in arb]), False))) == 1, 'conex', t)
print('ok aleator')
