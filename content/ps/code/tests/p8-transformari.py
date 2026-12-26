from harness import *
import sympy as sp
m = program()
ok('F empirica', m['dif_unif'] < .0025 and m['dif_exp'] < .0025)
aproape('media Y', m['y'].mean(), 1.5, .006); aproape('media X', m['x'].mean(), .5, .002); aproape('var X', m['x'].var(), .25, .003)
# simbolic: F(transformarea(u)) = u
u, l, a, b = sp.symbols('u lambda a b', positive=True)
ok('F_exp(X(u)) = u', sp.simplify(1 - sp.exp(-l * (-sp.log(1-u)/l)) - u) == 0)
ok('F_unif(Y(u)) = u', sp.simplify((a + (b-a)*u - a)/(b-a) - u) == 0)
