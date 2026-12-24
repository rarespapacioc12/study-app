from harness import *
from af import *
def text(n, es, *extra):
    return ' '.join(map(str, [n, len(es), *extra])) + '\n' + ''.join(f'{x} {y} {c}\n' for x, y, c in es)
def G_(n, es): return ' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}-{y}:{c}' for x, y, c in es)

EX = [(1,2,10),(1,3,-11),(2,4,11),(2,5,11),(5,6,13),(3,4,10),(4,6,12),(4,7,5),(3,7,4),(3,8,5),(8,7,5),(8,9,4),(9,7,3),(6,7,11)]
def verifica(n, es, opt):
    t = text(n, es); o = list(map(int, run(t).split())); arb = list(zip(o[2::2], o[3::2]))
    c = {}
    for x, y, w in es: c[x, y] = c[y, x] = w
    check(o[0] == opt and o[1] == len(arb) == n - 1 and all(e in c for e in arb) and sum(c[e] for e in arb) == opt, 'cost sau muchii', t)
    check(len(components(G(' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}-{y}' for x, y in arb), False))) == 1, 'nu este conex', t)
same(text(9, EX), '37 8 1 3 9 7 3 7 8 9 4 7 1 2 2 5 6 7')
verifica(9, EX, 37)

random.seed(1)
for _ in range(150):
    n = random.randint(1, 6)
    es = rand_graph(n, random.randint(0, 9), weights=(-5, 9), connected=True)
    verifica(n, es, mst_cost(G(G_(n, es), False)))
print('ok aleator')
