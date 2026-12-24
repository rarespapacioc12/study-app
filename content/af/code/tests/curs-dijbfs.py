from harness import *
from af import *

same('9 10 1\n1 5\n1 3\n1 9\n7 9\n4 9\n8 9\n4 8\n2 9\n2 3\n3 6\n', '0 2 1 2 1 2 2 2 1  0 3 1 9 1 3 9 9 1')

random.seed(1)
for _ in range(120):
    n = random.randint(1, 7); st = random.randint(1, n)
    es = rand_graph(n, random.randint(0, 10))
    s = G(' '.join([str(v) for v in range(1, n + 1)] + ['%d-%d' % e for e in es]), False); d = dist(s, st)
    out = list(map(int, run(f'{n} {len(es)} {st}\n' + ''.join('%d %d\n' % e for e in es)).split()))
    check(out[:n] == [-1 if d[v] == inf else d[v] for v in s.V], 'distanțe', es)
    for v in s.V:
        t = out[n + v - 1]
        check(t == 0 if v == st or d[v] == inf else (t, v) in s.w and d[t] + 1 == d[v], 'tata', es)
print('ok aleator')
