from harness import *
m = program()
ok('zero', [m['P_S'](2 * n, 0) for n in (1, 2, 3)] == [F(1, 2), F(3, 8), F(5, 16)])
rad = {-1: F(1, 2), 1: F(1, 2)}
for n in (5, 12):
    d = suma(*[rad] * n)
    ok(f'repartiția, n={n}', all(m['P_S'](n, k) == p for k, p in d.items()) and E(d) == 0 and Var(d) == n)
    ok(f'E|S|, n={n}', float(E(d, abs)) <= sqrt(n))
    ok(f'(c), n={n}', all(float(Pd(d, lambda k: abs(k) >= c * sqrt(n) - 1e-12)) <= 1 / c**2 for c in (.5, 1, 1.5, 2, 3)))
q = F(7, 10); d = suma(*[{-1: 1 - q, 1: q}] * 9)
ok('(e) exact', E(d) == 9 * (2 * q - 1) and Var(d) == 4 * 9 * q * (1 - q))
aproape('(e) media simulată', m['S'].mean(), 400, 4 * sqrt(840 / 10000))
aproape('(e) varianța simulată', m['S'].var(), 840, 4 * 840 * sqrt(2 / 10000))
