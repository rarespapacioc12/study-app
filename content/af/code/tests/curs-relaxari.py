from harness import *
from af import *

same('5 4 1\n1 2 1\n2 3 1\n3 4 1\n4 5 1\n', '1', 'lanț, ordine bună')
same('5 4 1\n4 5 1\n3 4 1\n2 3 1\n1 2 1\n', '4', 'lanț, ordine rea')
same('5 6 1\n1 2 5\n1 3 7\n2 4 1\n4 3 3\n4 5 -1\n3 2 -3\n', '2')
same('3 3 1\n1 2 1\n2 3 -3\n3 2 2\n', '3', 'circuit negativ')

random.seed(1)
for _ in range(250):
    n = random.randint(1, 6); s = random.randint(1, n)
    es = rand_graph(n, random.randint(0, 12), directed=True, weights=(-3, 9))
    H = G(' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}>{y}:{c}' for x, y, c in es), True); d = floyd(H)
    text = f'{n} {len(es)} {s}\n' + ''.join(f'{x} {y} {c}\n' for x, y, c in es)
    k = int(run(text))
    if any(d[s, v] < inf and d[v, v] < 0 for v in H.V): check(k == n, 'circuit negativ', text)
    else:   # cel mult numărul de arce al celui mai lung dintre drumurile minime cu cele mai puține arce
        need = max(min(len(p) - 1 for p in simple_paths(H, s, v) if cost(H, p) == d[s, v]) for v in H.V if d[s, v] < inf)
        check(k <= need <= n - 1, 'etape', text)
print('ok aleator')
