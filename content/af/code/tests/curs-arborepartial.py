from harness import *
from af import *

same('6 9\n4 6\n2 4\n2 6\n3 5\n3 6\n2 5\n1 3\n1 2\n5 6\n', '1 2 1 3 2 4 3 5 3 6')

random.seed(1)
for _ in range(150):
    n = random.randint(1, 8); es = rand_graph(n, random.randint(0, 14), connected=True)
    t = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es); o = list(map(int, run(t).split())); arb = list(zip(o[::2], o[1::2]))
    S = {frozenset(e) for e in es}
    check(len(arb) == n - 1 and all(frozenset(e) in S for e in arb), 'muchii', t)
    check(len(components(G(' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}-{y}' for x, y in arb), False))) == 1, 'conex', t)
print('ok aleator')
