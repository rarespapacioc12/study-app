from harness import *
from af import *

same('5\n0 3 9 8 3\n5 0 1 4 2\n6 6 0 4 5\n2 9 2 0 7\n7 9 3 2 0\n', '0 3 4 5 3 5 0 1 4 2 6 6 0 4 5 2 5 2 0 5 4 7 3 2 0')

random.seed(1)
for _ in range(200):
    n = random.randint(1, 6)
    a = [[0 if i == j or random.random() < .5 else random.randint(1, 9) for j in range(n)] for i in range(n)]
    text = f'{n}\n' + ''.join(' '.join(map(str, r)) + '\n' for r in a)
    want = []
    for i in range(n):   # Bellman-Ford din fiecare vârf
        d = [inf] * n; d[i] = 0
        for _k in range(n):
            for x in range(n):
                for y in range(n):
                    if a[x][y]: d[y] = min(d[y], d[x] + a[x][y])
        want += [0 if x == inf else x for x in d]
    check(run(text).split() == [str(x) for x in want], 'matrice', text)
print('ok aleator')
