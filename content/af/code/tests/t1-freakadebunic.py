from harness import *
from af import *

same('7 4\n4 5 6 7\n1 2\n1 3\n1 4\n3 5\n4 6\n6 7\n', '3 1 4 6')

random.seed(1)
for _ in range(200):
    n = random.randint(1, 9); p = {v: random.randint(1, v - 1) for v in range(2, n + 1)}
    names = list(range(2, n + 1)); random.shuffle(names); nm = dict(zip(range(2, n + 1), names)); nm[1] = 1
    p = {nm[v]: nm[u] for v, u in p.items()}; M = random.sample(range(1, n + 1), random.randint(0, n))
    es = [(v, u) if random.random() < .5 else (u, v) for v, u in p.items()]; random.shuffle(es)
    def anc(v): return [v] + (anc(p[v]) if v in p else [])
    want = sorted({next(x for x in anc(a) if x in anc(b)) for a, b in combinations(M, 2)})   # LCA pentru fiecare pereche
    text = f'{n} {len(M)}\n' + ' '.join(map(str, M)) + '\n' + ''.join(f'{x} {y}\n' for x, y in es)
    check(run(text).split() == [str(len(want)), *map(str, want)], 'strămoși comuni', text)
print('ok aleator')
