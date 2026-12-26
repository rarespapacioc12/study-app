from harness import *
m = program()
d = suma(bernoulli('0.4'), bernoulli('0.3'))
ok('masa', m['masa'] == d == {0: F(21, 50), 1: F(23, 50), 2: F(3, 25)})
ok('F', all(m['repartitie'](x) == Frep(d, x) for x in (-3, -.001, 0, .99, 1, 1.5, 2, 9)))
ok('momente', m['media'] == F(4, 10) + F(3, 10) and m['varianta'] == F(4, 10) * F(6, 10) + F(3, 10) * F(7, 10) == F(9, 20))
