from harness import *
m = program()
ok('identitatea simbolică', all(d == 0 for d in m['diferente']) and len(m['diferente']) == 9)
for a, b in ((1, 2), (.5, 3.7), (4, 4)):
    for n in (0, 1, 5, 12):
        aproape(f'{a}+{b}, n={n}', sum(poisson(a, k) * poisson(b, n-k) for k in range(n+1)), poisson(a+b, n), 1e-12)
np.random.seed(1); s = np.random.poisson(1, 10**6) + np.random.poisson(2, 10**6)
for n in range(6): aproape(f'simulare {n}', (s == n).mean(), poisson(3, n), .002)
