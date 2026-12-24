from harness import *
from af import *

def ok(n, es, want=None):
    text = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es); o = [*map(int, run(text).split())]; c = [0, *o[1:]]
    k = chromatic(G(' '.join([*map(str, range(1, n + 1)), *(f'{x}-{y}' for x, y in es)])))
    check(o[0] == k and (want is None or k == want) and len(c) == n + 1 and max(c) <= k and all(c[x] != c[y] for x, y in es), f'culori {k}', text + str(o))
P = lambda s: [tuple(map(int, e.split('-'))) for e in s.split()]
ok(6, P('1-2 1-3 1-5 2-3 3-5 4-5 4-6 5-6'), 3)
ok(6, P('1-5 1-4 1-6 2-5 4-5 4-6 2-6 2-3 3-6'), 3)   # a b d e f g = 1..6
ok(6, P('1-2 2-3 3-4 4-5 5-1 6-1 6-2 6-3 6-4 6-5'), 4)
print('ok curs')
random.seed(1)
for _ in range(150):
    n = random.randint(1, 6); ok(n, rand_graph(n, random.randint(0, 15)))
print('ok aleator')
