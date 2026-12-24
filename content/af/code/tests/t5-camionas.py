from harness import *
from af import *

same('6 6 7\n1 2 8\n2 5 6\n5 6 5\n1 3 7\n3 4 11\n4 6 3\n', '1')

random.seed(1)
for _ in range(200):
    n = random.randint(1, 6); g0 = random.randint(1, 9)
    es = rand_graph(n, random.randint(0, 10), weights=(1, 9), connected=True)
    s = G(' '.join([str(v) for v in range(1, n + 1)] + [f'{a}-{b}:{int(c < g0)}' for a, b, c in es]), False)
    exp = min(cost(s, p) for p in simple_paths(s, 1, n))   # toate drumurile elementare
    text = f'{n} {len(es)} {g0}\n' + ''.join('%d %d %d\n' % e for e in es)
    check(run(text).split() == [str(exp)], 'drumuri deteriorate', text)
print('ok aleator')
