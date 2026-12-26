from harness import *
import sympy as sp
m = program()
ok('n', (m['a'], m['b'], m['c_eroare'], m['c_incredere']) == (50000, 32000, 4, 2))
aproape('eps', m['d'], 0.02236, 1e-5)
ok('d este limita', F(1, 4) / (10000 * F(1, 2000)) == F(1, 20))
x, y, z = sp.symbols('x y z')
ok('p = 1/6', sp.integrate(1, (z, 0, 1 - x - y), (y, 0, 1 - x), (x, 0, 1)) == sp.Rational(1, 6))
aproape('simularea', m['I'].mean(), 1 / 6, 4 * sqrt(5 / 36 / m['a']))
