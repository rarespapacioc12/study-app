from harness import *
from af import *

same('5\n0 2 3 4 5\n2 0 4 5 1\n3 4 0 1 2\n4 5 1 0 3\n5 1 2 3 0\n',
     '0 2 3 4 3 2 0 3 4 1 3 3 0 1 2 4 4 1 0 3 3 1 2 3 0 0 1 1 2 2 1 0 2 3 1 1 2 0 1 1 2 3 1 0 2 2 1 1 2 0')

random.seed(1)
for _ in range(120):
    n = random.randint(1, 5)
    a = [[0 if i == j else random.randint(1, 5) for j in range(n)] for i in range(n)]
    text = f'{n}\n' + ''.join(' '.join(map(str, r)) + '\n' for r in a)
    D, N = [], []
    for i in range(n):
        for j in range(n):
            rest = [v for v in range(n) if v not in (i, j)]
            ps = [(0, 0)] if i == j else [(sum(a[x][y] for x, y in zip(p, p[1:])), 1 - len(p)) for r in range(len(rest) + 1) for q in permutations(rest, r) for p in [(i, *q, j)]]
            c, k = min(ps); D.append(c); N.append(-k)
    check(run(text).split() == [str(x) for x in D + N], 'matrice', text)
print('ok aleator')
