from harness import *
from af import *

# 1 cămașă, 2 cravată, 3 sacou, 4 curea, 5 ceas, 6 lenjerie, 7 pantaloni, 8 pantofi, 9 ciorapi
same('9 9\n1 2\n1 4\n2 3\n4 3\n6 7\n6 8\n7 4\n7 8\n9 8\n',
     '1/8 2/5 3/4 6/7 9/10 11/16 12/15 13/14 17/18 9 6 7 8 5 1 4 2 3', 'exemplul din curs')
same('6 8\n1 5\n1 6\n3 2\n3 5\n4 2\n5 2\n5 4\n6 2\n', '1/10 3/4 11/12 5/6 2/7 8/9 3 1 6 5 4 2', 'graful cu 6 vârfuri')

random.seed(1)
for _ in range(250):
    n = random.randint(1, 7)
    es = sorted(rand_graph(n, random.randint(0, 9), directed=True))
    s = G(' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}>{y}' for x, y in es), True)
    inp = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    t, o = run(inp).strip().split('\n')
    _, a, b, _ = dfs(s)
    check(t.split() == [f'{a[v]}/{b[v]}' for v in s.V], 'timpi', inp)
    if is_dag(s): check(is_topo(s, list(map(int, o.split()))), 'sortare', inp)
    else: check(o.strip() == 'circuit', 'circuit nedetectat', inp)
print('ok aleator')
