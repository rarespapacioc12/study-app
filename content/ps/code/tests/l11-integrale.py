from harness import *
import sympy as sp
m = program(**{'REPETARI = 0.01, 0.05, 1000': 'REPETARI = 0.01, 0.05, 200'})
R = m['rezultate']
ok('n', [R[k][1] for k in 'abc'] == [200000, 123371, 200000])
x = sp.symbols('x', positive=True)
I = sp.integrate(sp.cos(x) * sp.exp(-x), (x, 0, sp.oo)); J = sp.integrate(sp.cos(x)**2 * sp.exp(-x), (x, 0, sp.oo))
ok('(c) simbolic', I == sp.Rational(1, 2) and sp.simplify(J - sp.Rational(3, 5)) == 0)
aproape('(b) exact', integ(sin, 0, pi / 2), 1)
aproape('(c) varianța', R['c'][3], .35, 4 * .5 / 1000)
aproape('(b) varianța', R['b'][3], pi**2 / 8 - 1, 4 * .3 / 1000)
u = m['exponentiala'](10**6)
aproape('Exp(1): media', u.mean(), 1, .004); aproape('Exp(1): coada', np.mean(u > 2), exp(-2), .0014)
ok('proporții', all(R[k][2] == 1 and R[k][5] >= .99 for k in 'abc'))
