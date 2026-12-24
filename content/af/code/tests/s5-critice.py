from harness import *
from af import *

same('9 11\n1 8\n1 9\n3 5\n3 7\n4 3\n5 7\n6 2\n6 3\n8 4\n8 6\n9 4\n',
     'parinte: -1 6 4 8 3 3 5 1 4 disc: 1 8 4 3 5 7 6 2 9 low: 1 8 2 1 4 2 4 1 1 puncte critice: 3 6 muchii critice: 6-2', 'graful din temă')

random.seed(1)
for _ in range(250):
    n = random.randint(1, 8)
    es = rand_graph(n, random.randint(0, 11), connected=random.random() < .5)
    s = G(' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}-{y}' for x, y in es), False)
    inp = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    p, d, _, c, b = run(inp).strip('\n').split('\n')
    o = dfs(s)[0]
    check(list(map(int, d.split()[1:])) == [o.index(v) + 1 for v in s.V], 'disc', inp)
    check(list(map(int, c.split()[2:])) == cut_vertices(s), 'puncte critice', inp)
    check({frozenset(map(int, e.split('-'))) for e in b.split()[2:]} == set(map(frozenset, bridges(s))), 'muchii critice', inp)
print('ok aleator')
