from harness import *
m = program()
# exact, cu erori discrete: Z = ±1/2, Y = ±1
Z, Y = {-F(1, 2): F(1, 2), F(1, 2): F(1, 2)}, {-1: F(1, 2), 1: F(1, 2)}
for n in (2, 4):
    v = indep2(Z, *[Y] * n)
    X = f(lambda t: tuple(21 + t[0] + y for y in t[1:]), v)
    med = f(lambda t: sum(t) / n, X)
    ok(f'exact, n={n}', E(med) == 21 and Var(med) == F(1, 4) + F(1, n) and Cov(f(lambda t: t[:2], X)) == F(1, 4))
aproape('varianța simulată', m['medii'].var(), .25 + 1 / 400, 4 * .2525 * sqrt(2 / 20000))
ok('nu tinde la 0', m['medii'].var() > .24)
