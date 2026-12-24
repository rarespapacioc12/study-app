from harness import *
from af import *

same('4 4 2\n2 5 3 1\n4 1 8 2\n6 9 2 4\n1 3 7 5\n', '58', 'exemplul din PDF')
random.seed(1)
for _ in range(150):
    n, m, k = random.randint(1, 4), random.randint(1, 4), random.randint(1, 3); r = [[random.randint(0, 9) for _ in range(m)] for _ in range(n)]
    P = []
    for jos in combinations(range(n + m - 2), n - 1):
        i = j = 0; c = {(0, 0)}
        for q in range(n + m - 2): i, j = (i + 1, j) if q in jos else (i, j + 1); c.add((i, j))
        P.append(frozenset(c))
    best = max(sum(r[i][j] for i, j in frozenset().union(*S)) for S in combinations(P, min(k, len(P))))
    text = f'{n} {m} {k}\n' + ''.join(' '.join(map(str, l)) + '\n' for l in r)
    check(int(run(text)) == best, 'premiu', text)
print('ok aleator')
