from harness import *
from af import *
def text(n, es, *extra):
    return ' '.join(map(str, [n, len(es), *extra])) + '\n' + ''.join(f'{x} {y} {c}\n' for x, y, c in es)
def G_(n, es): return ' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}-{y}:{c}' for x, y, c in es)
def vitale(n, es):   # din definiție: muchiile comune tuturor arborilor parțiali de cost minim
    g0 = G(G_(n, es), False)
    return sorted((min(x, y), max(x, y)) for x, y, _ in set.intersection(*map(set, mst_all(g0))))

same('4 5\n1 2 1\n2 3 2\n4 3 1\n1 4 2\n1 3 6\n', '2 1 2 3 4')

random.seed(1)
for _ in range(110):
    n = random.randint(1, 6)
    es = rand_graph(n, random.randint(0, 9), weights=(1, 4), connected=True)
    v = vitale(n, es); t = text(n, es)
    check(run(t).split() == [str(len(v))] + [str(x) for e in v for x in e], f'muchii vitale {v}', t)
print('ok aleator')
