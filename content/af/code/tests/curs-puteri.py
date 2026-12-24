from harness import *
from af import *

E2 = '1 2\n2 3\n4 3\n4 6\n5 4\n6 5\n'
same('6 6 2\n' + E2, '0 0 1 0 0 0  0 0 0 0 0 0  0 0 0 0 0 0  0 0 0 0 1 0  0 0 1 0 0 1  0 0 0 1 0 0')
same('3 3 3\n1 2\n2 3\n3 1\n', '1 0 0 0 1 0 0 0 1', 'circuit de lungime n')

random.seed(1)
for _ in range(200):
    n = random.randint(1, 4); k = random.randint(1, 5)
    es = [(a, b) for a in range(1, n + 1) for b in range(1, n + 1) if random.random() < .45]   # și bucle
    text = f'{n} {len(es)} {k}\n' + ''.join('%d %d\n' % e for e in es)
    S = set(es); cnt = Counter()
    for p in product(range(1, n + 1), repeat=k + 1):   # toate șirurile de k + 1 vârfuri
        if all(e in S for e in zip(p, p[1:])): cnt[p[0], p[-1]] += 1
    check(run(text).split() == [str(cnt[a, b]) for a in range(1, n + 1) for b in range(1, n + 1)], 'număr de drumuri', text)
print('ok aleator')
