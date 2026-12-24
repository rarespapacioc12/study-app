from harness import *
from af import *

same('5 6 1\n1 2 5\n1 3 7\n2 4 1\n4 3 3\n4 5 -1\n3 2 -3\n', '0 4 7 6 5 0 4 7 5 4 0 4 7 5 4')

random.seed(1)
k = 0
while k < 200:
    n = random.randint(2, 6); s = random.randint(1, n)
    es = rand_graph(n, random.randint(0, 12), directed=True, weights=(-3, 9))
    H = G(' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}>{y}:{c}' for x, y, c in es), True)
    if negative_cycle(H): continue
    k += 1
    text = f'{n} {len(es)} {s}\n' + ''.join(f'{x} {y} {c}\n' for x, y, c in es)
    got = [l.split() for l in run(text).strip().split('\n')]
    check(got == [[str(r[v]) for v in H.V] for r in bellman_ford(H, s)[:len(got)]], 'etape', text)
    check(got[-1] == [str(x) for x in dist(H, s).values()], 'distanțe finale', text)
print('ok aleator')
