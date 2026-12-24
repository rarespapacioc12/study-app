from harness import *
from af import *
def text(n, es, *extra):
    return ' '.join(map(str, [n, len(es), *extra])) + '\n' + ''.join(f'{x} {y} {c}\n' for x, y, c in es)
def G_(n, es): return ' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}-{y}:{c}' for x, y, c in es)

EX = [(1,8,5),(1,9,9),(3,5,7),(3,7,4),(4,3,5),(5,7,5),(6,2,2),(6,3,9),(8,4,8),(8,6,7),(9,4,7)]
same(text(9, EX, 1), '1 8 5 8 6 7 6 2 2 8 4 8 4 3 5 3 7 4 7 5 5 4 9 7 43')

random.seed(1)
for _ in range(150):
    n = random.randint(1, 6)
    es = rand_graph(n, random.randint(0, 9), weights=(1, 6), connected=True)
    s = random.randint(1, n); t = text(n, es, s); o = list(map(int, run(t).split())); g0 = G(G_(n, es), False)
    check([tuple(o[i:i + 3]) for i in range(0, len(o) - 1, 3)] == prim(g0, s) and o[-1] == mst_cost(g0), 'pașii lui Prim', t)
print('ok aleator')
