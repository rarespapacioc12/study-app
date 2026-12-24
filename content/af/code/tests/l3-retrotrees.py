from harness import *
from af import *
def text(n, es, *extra):
    return ' '.join(map(str, [n, len(es), *extra])) + '\n' + ''.join(f'{x} {y} {c}\n' for x, y, c in es)
def G_(n, es): return ' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}-{y}:{c}' for x, y, c in es)

EX = '15 15 4 1 5 4 2 7 2 6 13 6 11 7 11 13 9 4 12 11 14 6 5 15 14 15 13 8 10 5 2 10 11 10 13 3 10 14 7 5 14 9 4 12 6 5 8'
same(EX, '125')

random.seed(1)
for _ in range(110):
    n = random.randint(1, 6)
    es = rand_graph(n, random.randint(0, 9), weights=(0, 9), connected=random.random() < 0.8)
    # forță brută: orice submulțime de muchii care lasă cel mult 2 componente (sau câte are graful, dacă are mai multe)
    tinta = max(2, len(components(G(G_(n, es), False)))) if n > 1 else 1
    best = min(sum(c for *_, c in s) for k in range(len(es) + 1) for s in combinations(es, k) if k <= n and len(components(G(G_(n, s), False))) <= tinta)
    t = text(n, es); check(run(t).split() == [str(best)], f'cost {best}', t)
print('ok aleator')
