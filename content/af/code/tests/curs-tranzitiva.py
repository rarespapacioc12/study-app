from harness import *
from af import *

same('6 5\n1 2\n2 3\n4 3\n5 4\n6 5\n', '0 1 1 0 0 0  0 0 1 0 0 0  0 0 0 0 0 0  0 0 1 0 0 0  0 0 1 1 0 0  0 0 1 1 1 0', 'exemplul 1')
same('6 6\n1 2\n2 3\n4 3\n4 6\n5 4\n6 5\n', '0 1 1 0 0 0  0 0 1 0 0 0  0 0 0 0 0 0  0 0 1 1 1 1  0 0 1 1 1 1  0 0 1 1 1 1', 'exemplul 2')

random.seed(1)
for _ in range(200):
    n = random.randint(1, 7)
    es = rand_graph(n, random.randint(0, 12), directed=True)
    H = G(' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{a}>{b}' for a, b in es), True)
    text = f'{n} {len(es)}\n' + ''.join('%d %d\n' % e for e in es)
    want = [int(any(b in reach(H, v) for v in H.adj[a])) for a in H.V for b in H.V]   # cel puțin un arc
    check(run(text).split() == [str(v) for v in want], 'închidere', text)
print('ok aleator')
