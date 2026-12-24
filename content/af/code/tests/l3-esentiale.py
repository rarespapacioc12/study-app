from harness import *
from af import *
def text(n, es, *extra):
    return ' '.join(map(str, [n, len(es), *extra])) + '\n' + ''.join(f'{x} {y} {c}\n' for x, y, c in es)
def G_(n, es): return ' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}-{y}:{c}' for x, y, c in es)
def vitale(n, es):   # din definiție: muchiile comune tuturor arborilor parțiali de cost minim
    g0 = G(G_(n, es), False)
    return sorted((min(x, y), max(x, y)) for x, y, _ in set.intersection(*map(set, mst_all(g0))))

EX = [(1,2,3),(3,2,4),(3,4,3),(1,3,2),(2,5,3),(5,4,1),(4,1,4)]
same(text(5, EX, 2), '2')
same(text(5, EX, 1), mst_cost(G(G_(5, EX), False)), 'exemplu, cerința 1')

random.seed(1)
for _ in range(110):
    n = random.randint(1, 6)
    es = rand_graph(n, random.randint(0, 9), weights=(1, 4), connected=True)
    for cer, exp in (1, mst_cost(G(G_(n, es), False))), (2, len(vitale(n, es))):
        t = text(n, es, cer); check(run(t).split() == [str(exp)], f'cerința {cer}: {exp}', t)
print('ok aleator')
