from harness import *
from af import *

same('8 9 2\n2 5\n1 3 6\n1 5 3\n1 6 1\n2 3 9\n5 6 5\n6 8 7\n3 6 2\n4 7 1000\n2 8 5\n', '5 0 5 0 0 5 0 2')

random.seed(1)
def caz(n, es, F):
    text = f'{n} {len(es)} {len(F)}\n{" ".join(map(str, F))}\n' + ''.join('%d %d %d\n' % e for e in es)
    d = floyd(G(' '.join([str(v) for v in range(1, n + 1)] + ['%d-%d:%d' % e for e in es]), False))
    exp = []
    for v in range(1, n + 1):
        best = min((d[f, v], f) for f in F)
        exp.append('0' if v in F or best[0] == inf else str(best[1]))
    check(run(text).split() == exp, 'fortărețe', text)
caz(5, [(5, 4, 3), (5, 2, 2), (3, 1, 3), (2, 4, 2), (4, 1, 2), (4, 5, 0)], [3, 4])   # cost 0
for i in range(200):
    n = random.randint(1, 7)
    caz(n, rand_graph(n, random.randint(0, 12), weights=(i % 2, 4)), random.sample(range(1, n + 1), random.randint(1, n)))
print('ok aleator')
