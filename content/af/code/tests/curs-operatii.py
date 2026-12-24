from harness import *
from af import *
def text(n, es, *extra):
    return ' '.join(map(str, [n, len(es), *extra])) + '\n' + ''.join(f'{x} {y} {c}\n' for x, y, c in es)
def G_(n, es): return ' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}-{y}:{c}' for x, y, c in es)
G6 = [(4,6,2),(2,4,3),(2,6,5),(3,5,8),(3,6,9),(2,5,10),(1,3,11),(1,2,15),(5,6,20)]
G10 = [(4,7,1),(2,8,4),(6,10,5),(2,6,7),(5,9,10),(1,3,11),(6,8,12),(1,4,15),(4,6,20),(1,2,22),(2,3,23),(5,10,24),(6,7,35),(9,10,40)]

same(text(6, G6), '6 14 5')
same(text(10, G10), '10 24 9', 'graful cu 10 vârfuri')

random.seed(1)
for _ in range(150):
    n = random.randint(1, 6)
    es = rand_graph(n, random.randint(0, 9), weights=(1, 9), connected=True)
    t = text(n, es); a, b, c = map(int, run(t).split())
    k = kruskal(G(G_(n, es), False)); o = sorted(es, key=lambda e: e[2])
    check((a, b, c) == (n, 2 * (o.index(k[-1]) + 1) if k else 0, n - 1) and b <= 2 * len(es), 'numărul de operații', t)
print('ok aleator')
