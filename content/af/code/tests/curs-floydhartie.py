from harness import *
from af import *

same('4 8 3 2\n1 2 5\n1 3 10\n1 4 1\n2 3 3\n3 4 2\n4 1 3\n4 2 20\n4 3 16\n', '''
k=0  0 5 10 1  inf 0 3 inf  inf inf 0 2  3 20 16 0   0 1 1 1  0 0 2 0  0 0 0 3  4 4 4 0
k=1  0 5 10 1  inf 0 3 inf  inf inf 0 2  3 8 13 0    0 1 1 1  0 0 2 0  0 0 0 3  4 1 1 0
k=2  0 5 8 1   inf 0 3 inf  inf inf 0 2  3 8 11 0    0 1 2 1  0 0 2 0  0 0 0 3  4 1 2 0
k=3  0 5 8 1   inf 0 3 5    inf inf 0 2  3 8 11 0    0 1 2 1  0 0 2 3  0 0 0 3  4 1 2 0
k=4  0 5 8 1   8 0 3 5      5 10 0 2     3 8 11 0    0 1 2 1  4 0 2 3  4 1 0 3  4 1 2 0
3 4 1 2''')

random.seed(1)
k = 0
while k < 150:
    n = random.randint(1, 5); x, y = random.randint(1, n), random.randint(1, n)
    es = rand_graph(n, random.randint(0, 10), directed=True, weights=(-3, 9))
    H = G(' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{a}>{b}:{c}' for a, b, c in es), True)
    if negative_cycle(H): continue
    k += 1
    text = f'{n} {len(es)} {x} {y}\n' + ''.join('%d %d %d\n' % e for e in es)
    ls = [l.split() for l in run(text).strip().split('\n')]
    for i in range(n + 1):
        D = ls[i * (2 * n + 1) + 1:][:n]; P = ls[i * (2 * n + 1) + n + 1:][:n]
        check(D == [[str(v) for v in r] for r in floyd_after(H, range(1, i + 1))], f'D({i})', text)
    for a in H.V:   # matricea finală p dă drumuri de cost minim
        for b in H.V:
            if D[a - 1][b - 1] == 'inf': continue
            p = [b]
            while p[-1] != a: p.append(int(P[a - 1][p[-1] - 1]))
            check(cost(H, p[::-1]) == int(D[a - 1][b - 1]), 'predecesori', text)
    if dist(H, x)[y] < inf: p = [int(v) for v in ls[-1]]; check((p[0], p[-1], cost(H, p)) == (x, y, dist(H, x)[y]), 'drum', text)
    else: check(ls[-1][0] == 'nu', 'fără drum', text)
print('ok aleator')
