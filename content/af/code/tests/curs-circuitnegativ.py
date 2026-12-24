from harness import *
from af import *

same('3 3\n1 2 1\n2 3 -3\n3 1 1\n', 'DA')
same('3 3\n1 2 1\n2 3 -3\n3 1 2\n', 'NU', 'circuit de cost 0')
same('2 1\n1 1 -1\n', 'DA', 'buclă negativă')
n = 100
same(f'{n} {n * (n - 1)}\n' + ''.join(f'{i} {j} -1000\n' for i in range(1, n + 1) for j in range(1, n + 1) if i != j), 'DA', 'fără depășire')

random.seed(1)
yes = 0
for _ in range(250):
    n = random.randint(1, 6)
    es = rand_graph(n, random.randint(0, 12), directed=True, weights=(-4, 7))
    w = {(x, y): c for x, y, c in es}
    want = any(all(e in w for e in c) and sum(w[e] for e in c) < 0
               for r in range(2, n + 1) for p in permutations(range(1, n + 1), r) for c in [list(zip(p, p[1:] + p[:1]))])
    yes += want
    text = f'{n} {len(es)}\n' + ''.join('%d %d %d\n' % e for e in es)
    check(run(text) == ('DA' if want else 'NU'), 'circuit negativ', text)
check(30 < yes < 220, 'cazuri variate')
print('ok aleator')
