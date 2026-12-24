from harness import *
from af import *

same('5 6 1\n1 2 5\n1 3 7\n2 4 1\n4 3 3\n4 5 -1\n3 2 -3\n', 'NU', 'graful din curs')
same('4 4 1\n1 2 5\n2 3 1\n3 4 -4\n4 2 2\n', '4 2 3 4', 'circuit')
same('3 2 1\n2 3 -5\n3 2 1\n', 'NU', 'circuit inaccesibil')

random.seed(1)
neg = 0
for _ in range(300):
    n = random.randint(1, 7); s = random.randint(1, n)
    es = rand_graph(n, random.randint(0, 14), directed=True, weights=(-5, 7))
    H = G(' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}>{y}:{c}' for x, y, c in es), True); d = floyd(H)
    text = f'{n} {len(es)} {s}\n' + ''.join(f'{x} {y} {c}\n' for x, y, c in es)
    out = run(text).split()
    if any(d[s, v] < inf and d[v, v] < 0 for v in H.V):
        neg += 1; p = [int(x) for x in out]
        check(p[0] == p[-1] and len(set(p)) == len(p) - 1 and all(e in H.w for e in zip(p, p[1:])) and cost(H, p) < 0, 'circuit valid', text)
    else: check(out == ['NU'], 'fără circuit', text)
check(30 < neg < 270, 'cazuri variate')
print('ok aleator')
