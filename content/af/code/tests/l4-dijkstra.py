from harness import *
from af import *

same('5 6\n1 2 1\n1 4 2\n4 3 4\n2 3 2\n4 5 3\n3 5 6\n', '1 3 2 5')

random.seed(1)
def caz(n, es):
    text = f'{n} {len(es)}\n' + ''.join('%d %d %d\n' % e for e in es)
    d = floyd(G(' '.join([str(v) for v in range(1, n + 1)] + ['%d>%d:%d' % e for e in es]), True))
    check(run(text).split() == [str(0 if d[1, v] == inf else d[1, v]) for v in range(2, n + 1)], 'distanțe', text)
caz(2, []); caz(3, [(2, 3, 1)])
caz(4, [(1, 2, 10**9), (2, 3, 10**9), (3, 4, 10**9)])   # depășește int
for _ in range(150):
    n = random.randint(2, 7)
    caz(n, rand_graph(n, random.randint(0, 15), directed=True, weights=(0, 9)))
print('ok aleator')
