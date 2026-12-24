from harness import *
from af import *

same('6 11 1\n1 2 15\n1 3 11\n3 5 8\n3 6 9\n5 2 10\n5 6 20\n2 4 3\n2 6 2\n6 2 5\n6 4 2\n4 6 1\n', '0 15 11 18 19 17 ' * 2)

random.seed(1)
for _ in range(150):
    n = random.randint(1, 7); a = random.randint(1, n)
    es = rand_graph(n, random.randint(0, 16), directed=True, weights=(0, 9))
    d = dist(G(' '.join([str(v) for v in range(1, n + 1)] + ['%d>%d:%d' % e for e in es]), True), a)
    text = f'{n} {len(es)} {a}\n' + ''.join('%d %d %d\n' % e for e in es)
    check(run(text).split() == [str(d[v]) for v in range(1, n + 1)] * 2, 'distanțe', text)
print('ok aleator')
