from harness import *
from af import *

same('5 6\n1 3 1\n1 4 4\n2 3 2\n2 4 7\n3 5 2\n4 5 1\n', '2 7 1 4 5 2 3', 'exemplul din PDF')
random.seed(1)
for _ in range(200):
    n = random.randint(1, 6); e = [(i, j, random.randint(0, 9)) for i in range(1, n + 1) for j in range(i + 1, n + 1) if random.random() < .5]
    # forță brută: mulțimi de arce cu cel mult un succesor și un predecesor
    best = min((n - k, sum(x[2] for x in M)) for k in range(min(n, len(e) + 1)) for M in combinations(e, k) if len({x[0] for x in M}) == len({x[1] for x in M}) == k)
    text = f'{n} {len(e)}\n' + ''.join('%d %d %d\n' % x for x in e); L = [list(map(int, l.split())) for l in run(text).strip().split('\n')]
    c = {x[:2]: x[2] for x in e}; ok = all(a in c for p in L[1:] for a in zip(p, p[1:]))
    check(tuple(L[0]) == best and ok and sorted(v for p in L[1:] for v in p) == list(range(1, n + 1)) and len(L) - 1 == best[0] and sum(c[a] for p in L[1:] for a in zip(p, p[1:])) == best[1], 'acoperire', text)
print('ok aleator')
