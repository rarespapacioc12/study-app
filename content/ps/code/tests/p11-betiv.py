from harness import *
m = program()
d = suma(*[{-1: F(1, 2), 1: F(1, 2)}] * 100)
ok('exact', m['exact'] == Pd(d, lambda s: abs(s) <= 20))
ok('strict', m['strict'] == Pd(d, lambda s: abs(s) < 20))
aproape('TLC', m['tlc'], .9545, 5e-5)
aproape('corectat', m['corectat'], .9643, 5e-5)
ok('corecția ajută', abs(m['corectat'] - m['exact']) < abs(m['tlc'] - m['exact']) / 10)
