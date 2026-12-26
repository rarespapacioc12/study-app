from harness import *
m = program()
# independent: regula produsului pe conținutul urnei
r = {(1, 1): F(1, 2)*F(1, 3), (1, 0): F(1, 2)*F(2, 3), (0, 1): F(1, 2)*F(2, 3), (0, 0): F(1, 2)*F(1, 3)}
ok('repartitia', m['masa'] == r)
ok('cov', m['cov'] == Cov(r) == F(-1, 12)); aproape('rho', m['rho'], -1/3); ok('dependente', not m['independente'])
# numărul de roșii este hipergeometric
h = {k: F(comb(2, k) * comb(2, 2-k), comb(4, 2)) for k in range(3)}
ok('Var[N]', m['var1'] == m['var2'] == Var(h) == F(1, 3))
