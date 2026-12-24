from harness import *
from af import *

same('4 4\n1 2 3\n1 3 1\n2 3 1\n1 4 5\n2\n1 2 3\n1 2 4\n', '10')

random.seed(1)
for _ in range(150):
    n = random.randint(1, 6)
    es = rand_graph(n, random.randint(0, 9), weights=(1, 4))
    if es and random.random() < .3: x, y, _c = es[0]; es.append((y, x, random.randint(1, 4)))   # muchie paralelă
    G_ = g(G(' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}-{y}:{c}' for x, y, c in es)))
    qs = [(i, j, k) for i in range(1, n + 1) for j in range(1, n + 1) for k in range(1, n + 1)]
    text = f'{n} {len(es)}\n' + ''.join(f'{x} {y} {c}\n' for x, y, c in es) + f'{len(qs)}\n' + ''.join('%d %d %d\n' % q for q in qs)
    # forță brută: k apare pe un lanț elementar de cost minim
    on = {}
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            ps = simple_paths(G_, i, j); b = min((cost(G_, p) for p in ps), default=None)
            on[i, j] = {v for p in ps if cost(G_, p) == b for v in p}
    check(run(text).strip() == ''.join(str(int(k in on[i, j])) for i, j, k in qs), 'răspunsuri', text)
print('ok aleator')
