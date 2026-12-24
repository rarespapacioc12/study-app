from harness import *
from af import *

E4 = '4 6 1\n1 2 2\n1 3 4\n1 4 3\n2 3 5\n2 4 2\n3 4 4\n'
same(E4, '0 1 1 1\n0 1 1 2')

random.seed(1)
for _ in range(200):
    n = random.randint(1, 6); s = random.randint(1, n)
    es = rand_graph(n, random.randint(0, 11), weights=(1, 9), connected=True)
    H = G(' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}-{y}:{c}' for x, y, c in es), False)
    text = f'{n} {len(es)} {s}\n' + ''.join(f'{x} {y} {c}\n' for x, y, c in es)
    trees = []
    for l in run(text).strip().split('\n'):
        t = [(int(p), v) for v, p in enumerate(l.split(), 1) if p != '0']
        check(len(t) == n - 1 and all(e in H.w for e in t), 'muchii', text)
        T = G(' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}-{y}:{H.w[x, y]}' for x, y in t), False)
        check(len(components(T)) == 1, 'arbore', text); trees.append(T)
    check(dist(trees[0], s) == dist(H, s), 'drumuri minime', text)
    check(sum(c for *_, c in trees[1].E) == mst_cost(H), 'APCM', text)
print('ok aleator')
