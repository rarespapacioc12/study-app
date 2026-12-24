from harness import *
from af import *

same('5 7 2\n1 2\n2 1\n2 2\n3 2\n2 5\n5 3\n4 5\n', '1 0 2 -1 1')

random.seed(1)
for _ in range(150):
    n = random.randint(1, 7)
    es = rand_graph(n, random.randint(0, 12), directed=True)
    s = random.randint(1, n)
    text = f'{n} {len(es)} {s}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    # referință: numărul minim de arce din matricea de adiacență, prin Floyd-Warshall
    d = [[0 if i == j else 1 if (i, j) in es else inf for j in range(1, n + 1)] for i in range(1, n + 1)]
    for k in range(n):
        for i in range(n):
            for j in range(n): d[i][j] = min(d[i][j], d[i][k] + d[k][j])
    check(run(text).split() == [str(-1 if x == inf else x) for x in d[s - 1]], 'distanțe', text)
print('ok aleator')
