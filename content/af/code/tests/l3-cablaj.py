from harness import *
from af import *

from math import hypot
same('4\n0 0\n0 3\n4 3\n4 0\n', '10.000')

random.seed(1)
for i in range(150):
    n = random.randint(1, 6) if i else 1; r = random.choice([2, 9, 30000])
    p = [(random.randint(-r, r), random.randint(-r, r)) for _ in range(n)]
    es = [(i, j, hypot(p[i][0] - p[j][0], p[i][1] - p[j][1])) for i in range(n) for j in range(i)]
    def leaga(t):
        c = list(range(n))
        for a, b, _ in t: c = [c[a] if x == c[b] else x for x in c]
        return len(set(c)) == 1
    best = min(sum(e[2] for e in t) for t in combinations(es, n - 1) if leaga(t))
    t = f'{n}\n' + ''.join(f'{x} {y}\n' for x, y in p); check(abs(float(run(t)) - best) < 0.0011, f'cost {best}', t)
print('ok aleator')
