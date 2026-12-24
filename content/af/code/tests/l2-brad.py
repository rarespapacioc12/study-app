from harness import *
from af import *

same('2\n5 5\n1 2\n2 3\n3 4\n4 1\n2 5\n', 1)
same('1\n5 5\n1 2\n2 3\n3 4\n4 1\n2 5\n', 'DA', 'cerința 1')
same('2\n3 3\n1 2\n2 3\n3 1\n', 0, 'triunghi, cerința 2')

random.seed(1)
for _ in range(150):
    n = random.randint(1, 6); es = rand_graph(n, random.randint(0, 7)); vs = [*map(str, range(1, n + 1))]
    bip = lambda e: bipartite(' '.join([*vs, *(f'{x}-{y}' for x, y in e)]))
    body = f'\n{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    check(run('1' + body).strip() == ('DA' if bip(es) else 'NU'), 'cerința 1', body)
    want = sum(bip([*es, (x, y)]) for x in range(1, n + 1) for y in range(x + 1, n + 1) if (x, y) not in es and (y, x) not in es)
    check(int(run('2' + body)) == want, f'cerința 2, așteptat {want}', body)
print('ok aleator')
