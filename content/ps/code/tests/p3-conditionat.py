from harness import *
m = program()
ok('b', m['P'](m['A_si_B']) == F(1, 4) and m['P'](m['A_si_B'], m['C']) == 0 and m['P'](m['A'], m['C']) == F(1, 2))
om = spatiu((0, 1), (0, 1))
ok('independente', indep(om, lambda w: w[0], lambda w: w[1]))
ok('dependente condiționat', not indep([w for w in om if sum(w) == 1], lambda w: w[0], lambda w: w[1]))
# (a), simbolic: P(A∩B^c|C) - P(A|C)P(B^c|C) = -(P(A∩B|C) - P(A|C)P(B|C))
import sympy as sp
a, b, ab = sp.symbols('a b ab')
ok('identitatea', sp.expand((a - ab) - a * (1 - b) + (ab - a * b)) == 0 and m['verificate'] > 0)
