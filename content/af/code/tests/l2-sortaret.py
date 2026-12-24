from harness import *
from af import *

same('9 8\n1 2\n1 3\n3 4\n3 5\n5 9\n4 6\n4 7\n4 8\n', '1 3 5 9 4 8 7 6 2')
same('1 0\n', '1', 'un vârf')

random.seed(1)
for _ in range(200):
    n = random.randint(1, 8)
    p = random.sample(range(1, n + 1), n)     # ordine ascunsă, deci graful este aciclic
    es = [(p[x - 1], p[y - 1]) for x, y in rand_graph(n, random.randint(0, 14))]
    s = ' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}>{y}' for x, y in es)
    inp = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    got = list(map(int, run(inp).split()))
    check(is_topo(G(s, True), got), f'nu este sortare topologică: {got}', inp)
print('ok aleator')
