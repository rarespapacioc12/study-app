from harness import *
m = program()
import sympy as sp
x, mu = m['x'], m['mu']
ok('identitatea', sp.simplify(m['diferenta'] - (x - mu)**2 / (x * mu**2)) == 0)
ok('strict', all(a > b for a, b in m['teste']) and len(m['teste']) == 1000)
ok('zarul', m['medii'](range(1, 7), [1] * 6) == (F(49, 120), F(2, 7)))
ok('constant', m['medii']([5], [1]) == (F(1, 5), F(1, 5)))
