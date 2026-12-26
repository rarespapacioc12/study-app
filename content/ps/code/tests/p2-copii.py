from harness import *
import sympy as sp
m = program()
om = spatiu('bf', 'bf', 'bf')
A = lambda w: w in (('b',) * 3, ('f',) * 3)
B = lambda w: w.count('b') < 2
C = lambda w: not A(w)
ok('A,B și B,C independente; A,C nu', indep(om, A, B) and indep(om, B, C) and not indep(om, A, C))
ok('valorile', (P(A, om), P(B, om), P(C, om)) == (F(1, 4), F(1, 2), F(3, 4)))
p = m['p']; q = 1 - p
ok('forma factorizată', sp.simplify(m['ab'] - 3 * p**2 * q**2 * (2 * p - 1) * (-1)) == 0 or sp.simplify(m['ab'] + 3 * p**2 * q**2 * (1 - 2 * p)) == 0)
ok('bc = -ab', sp.simplify(m['ab'] + m['bc']) == 0)
ok('ac', sp.simplify(m['ac'] + (1 - 3 * p * q) * 3 * p * q) == 0)
ok('rădăcini', sp.solveset(m['ab'], p, sp.Interval(0, 1)) == sp.FiniteSet(0, sp.Rational(1, 2), 1))
# cu numere: p = 0,6
b = bin(3, F(3, 5))
aproape('p=0,6', m['ab'].subs(p, sp.Rational(3, 5)), b[0] - (b[0] + b[3]) * (b[0] + b[1]))
