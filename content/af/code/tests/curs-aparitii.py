from harness import *
from af import *

same('TCTGTCTCTGATCTA\nTCT\n', 'toate: 4 | 0 4 6 11 disjuncte: 3 | 0 4 11', 'slide 4')
same('GTCTCTGATCTA\nTCT\n', 'toate: 3 | 1 3 8 disjuncte: 2 | 1 8', 'slide 3')

random.seed(1)
for _ in range(200):
    S = ''.join(random.choices('AB', k=random.randint(1, 12))); P = ''.join(random.choices('AB', k=random.randint(1, 4))); a = find_all(S, P); m = len(P)
    best = max(k for k in range(len(a) + 1) for X in combinations(a, k) if all(y - x >= m for x, y in zip(X, X[1:])))
    o = [l.split() for l in run(f'{S}\n{P}\n').strip().split('\n')]; d = list(map(int, o[1][3:]))
    check(o[0] == ['toate:', str(len(a)), '|', *map(str, a)] and int(o[1][1]) == best == len(d) and set(d) <= set(a) and all(y - x >= m for x, y in zip(d, d[1:])), 'apariții', f'{S} {P}')
print('ok aleator')
