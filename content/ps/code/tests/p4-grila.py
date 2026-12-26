from harness import *
m = program()
d = bin(10, F(1, 5)); ok('a', (m['media'], m['varianta']) == (E(d), Var(d)) == (2, F(8, 5)))
ok('suma Bernoulli', suma(*[bernoulli(F(1, 5))] * 10) == m['masa'])
ok('b', m['mod'] == 2 and all(r == F(11 - k, 4 * k) for k, r in m['rapoarte'].items()))
for c in (F(1, 4), F(1, 3), F(1), F(2, 7)):
    s = suma(*[{1: F(1, 5), -c: F(4, 5)}] * 10)
    ok(f'c={c}', m['punctaj'](c) == (E(s), Var(s)) == (2 - 8 * c, F(8, 5) * (1 + c)**2))
ok('d', m['punctaj'](F(1, 4)) == (0, F(5, 2)))
