from harness import *
from math import gcd

same('2\n3 6\n', '-1')
same('2\n3 5\n', '7', 'monede 3 și 5')

random.seed(1)
for it in range(250):
    v = [random.randint(1 if it % 10 == 0 else 2, 14) for _ in range(random.randint(1, 5))]
    # referință: toate sumele posibile până la 400 (limita Frobenius este sub 14 * 14)
    ok = [True] + [False] * 400
    for s in range(1, 401): ok[s] = any(s >= x and ok[s - x] for x in v)
    bad = [s for s in range(401) if not ok[s]]
    exp = -1 if gcd(*v) != 1 or not bad else max(bad)
    text = f'{len(v)}\n{" ".join(map(str, v))}\n'
    check(run(text).split() == [str(exp)], 'sumă', text)
print('ok aleator')
