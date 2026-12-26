from harness import *
m = program()
xy = {-1: F(1, 2), 1: F(1, 2)}
var = lambda a, b: Var(suma(f(lambda x: a * x, xy), f(lambda y: b * y, xy)))
ok('a', [m['momente'](*p) for p in ((100, 0), (50, 10), (40, 12))] == [(0, 10000), (0, 2600), (0, 1744)])
ok('a, prin convolutie', [var(100, 0), var(50, 10), var(40, 12)] == [10000, 2600, 1744])
ok('b intreg', m['optim'] == (5, 19) and m['momente'](5, 19)[1] == 386 and all(a * 10 + b * 50 == 1000 for a, b in m['portofolii']))
ok('vecinii', m['momente'](0, 20)[1] == 400 and m['momente'](10, 18)[1] == 424)
import sympy as sp
t = sp.symbols('t'); s = sp.solve(sp.diff((100 - 5 * t)**2 + t**2, t), t)
ok('b real', s == [sp.Rational(250, 13)] and m['b'] == F(250, 13) and m['momente'](F(50, 13), F(250, 13))[1] == F(5000, 13))
