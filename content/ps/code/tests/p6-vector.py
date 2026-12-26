from harness import *
m = program()
d = unif([(0, 0), (0, 1), (1, 0), (1, 2), (2, 1), (2, 2)])
ok('marginale', m['pX'] == marg(d, 0) == unif([0, 1, 2]) and m['pY'] == marg(d, 1))
ok('dependente', m['independente'] is False and not sunt_indep(d))
ok('cov', m['cov'] == Cov(d) == F(1, 3)); aproape('rho', m['rho'], rho(d)); aproape('rho 1/2', m['rho'], .5)
ok('var suma', m['var1'] == m['var2'] == Var(d, lambda t: t[0] + t[1]) == 2)
