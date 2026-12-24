from harness import *
from af import *

same('4 6 1\n1 2 2\n1 3 4\n1 4 3\n2 3 5\n2 4 2\n3 4 4\n', '0 2 4 3  8  0 2 4 4')

random.seed(1)
for _ in range(120):
    n = random.randint(2, 6); a = random.randint(1, n)
    es = rand_graph(n, random.randint(0, 8), weights=(1, 6), connected=True)
    s = G(' '.join('%d-%d:%d' % e for e in es), False); d = dist(s, a)
    text = f'{n} {len(es)} {a}\n' + ''.join('%d %d %d\n' % e for e in es)
    l = [list(map(int, x.split())) for x in run(text).strip().split('\n')]
    check(l[0] == [d[v] for v in s.V], 'distanțe în graf', text)
    check(l[1] == [mst_cost(s)], 'costul arborelui', text)
    trees = [dist(G(' '.join('%d-%d:%d' % e for e in t), False), a) for t in mst_all(s)]
    check(l[2] in [[t[v] for v in s.V] for t in trees], 'distanțe în arbore', text)
print('ok aleator')
