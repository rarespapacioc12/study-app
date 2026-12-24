from harness import *
from itertools import combinations

same('4\n3 3 1 1\n', 'NU: k=2, 6 > 4')
same('8\n3 4 2 1 3 4 1 2\n', 'DA', 'exemplul Havel-Hakimi')
same('5\n3 3 2 3 2\n', 'NU: suma este impara', 'studenții')

def table(n):
    pairs, r = list(combinations(range(n), 2)), set()
    for m in range(1 << len(pairs)):
        d = [0] * n
        for i, (a, b) in enumerate(pairs):
            if m >> i & 1: d[a] += 1; d[b] += 1
        r.add(tuple(d))
    return r
T = {n: table(n) for n in range(1, 7)}
random.seed(1)
yes = 0
for _ in range(300):
    n = random.randint(2, 6)
    d = tuple(random.randint(0, n if random.random() < .1 else n - 1) for _ in range(n))
    yes += d in T[n]
    got = run(f'{n}\n{" ".join(map(str, d))}\n').strip()
    check((got == 'DA') == (d in T[n]), got, str(d))
check(50 < yes < 250, 'cazuri dezechilibrate')
print('ok aleator')
