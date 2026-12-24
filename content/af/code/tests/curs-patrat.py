from harness import *
from itertools import combinations
from collections import Counter

same('4 2\n1 2\n3 4\n', '3', 'două muchii disjuncte')
same('3 2\n1 2\n2 3\n', '1', 'lanț cu 3 vârfuri')

# numărul tuturor grafurilor cu fiecare vector de grade, prin enumerare
def table(n):
    pairs, c = list(combinations(range(n), 2)), Counter()
    for m in range(1 << len(pairs)):
        d = [0] * n
        for i, (a, b) in enumerate(pairs):
            if m >> i & 1: d[a] += 1; d[b] += 1
        c[tuple(d)] += 1
    return c
T = {n: table(n) for n in range(1, 7)}
random.seed(1)
for _ in range(150):
    n = random.randint(1, 6)
    es = rand_graph(n, random.randint(0, 9))
    d = tuple(sum(v in e for e in es) for v in range(1, n + 1))
    inp = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    check(int(run(inp)) == T[n][d], f'așteptat {T[n][d]}', inp)
print('ok aleator')
