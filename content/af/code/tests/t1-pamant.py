from harness import *
from af import *

same('10 7\n1 2\n2 8\n4 6\n3 5\n3 10\n5 10\n5 7\n', '4 1 3 4 9 2 2 5')

random.seed(1)
for _ in range(250):
    n = random.randint(1, 8)
    es = rand_graph(n, random.randint(0, 11))
    s = G(' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}-{y}' for x, y in es), False)
    inp = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    c, k = [min(x) for x in components(s)], cut_vertices(s)
    check(list(map(int, run(inp).split())) == [len(c)] + sorted(c) + [len(k)] + k, 'rezultat', inp)
print('ok aleator')
