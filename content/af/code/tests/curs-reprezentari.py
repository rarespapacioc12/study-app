from harness import *
from af import *

same('5 7\n1 2\n1 5\n2 5\n2 4\n2 3\n3 4\n4 5\n', '0 1 0 0 1  1 0 1 1 1  0 1 0 1 0  0 1 1 0 1  1 1 0 1 0  1: 2 5  2: 1 5 4 3  3: 2 4  4: 2 3 5  5: 1 2 4')

random.seed(1)
for _ in range(120):
    n = random.randint(1, 6); es = rand_graph(n, random.randint(0, 9)); text = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    l = run(text).strip('\n').split('\n'); has = lambda i, j: (i, j) in es or (j, i) in es
    check([[int(x) for x in r.split()] for r in l[:n]] == [[int(has(i, j)) for j in range(1, n + 1)] for i in range(1, n + 1)], 'matrice', text)
    check([sorted(map(int, r.split()[1:])) for r in l[n:]] == [[j for j in range(1, n + 1) if has(i, j)] for i in range(1, n + 1)], 'liste', text)
print('ok aleator')
