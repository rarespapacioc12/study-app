from harness import *
from af import *
def text(n, es, *extra):
    return ' '.join(map(str, [n, len(es), *extra])) + '\n' + ''.join(f'{x} {y} {c}\n' for x, y, c in es)
def G_(n, es): return ' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}-{y}:{c}' for x, y, c in es)
G6 = [(4,6,2),(2,4,3),(2,6,5),(3,5,8),(3,6,9),(2,5,10),(1,3,11),(1,2,15),(5,6,20)]

same(text(6, G6), '33 33 33 33 33 33')
same(text(3, [(1,2,-4),(2,3,-1),(1,3,2)]), '-5 -5 -5', 'costuri negative')

random.seed(1)
for _ in range(150):
    n = random.randint(1, 6)
    es = rand_graph(n, random.randint(0, 9), weights=(-9, 9), connected=True)
    t = text(n, es); check(run(t).split() == [str(mst_cost(G(G_(n, es), False)))] * n, 'cost', t)
print('ok aleator')
