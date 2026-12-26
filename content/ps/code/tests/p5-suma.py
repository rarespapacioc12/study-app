from harness import *
m = program()
ok('a', m['varianta_sumei'] == m['suma_variantelor'] == F(3, 4))
b = spatiu((0, 1), (0, 1)); ev = [lambda w: w[0] == 1, lambda w: w[1] == 1, lambda w: w[0] ^ w[1] == 1]
ok('doua cate doua, nu impreuna', all(indep(b, s, t) for s, t in combinations(ev, 2)) and not indep(b, *ev))
ok('b', all(z == (F(7 * n, 2), F(35 * n, 12), F(7, 2), F(35, 12 * n)) for n, z in m['zaruri'].items()))
s = suma(*[zar] * 12); ok('n = 12, convolutie', (E(s), Var(s)) == (42, 35))
ok('binomiala', all(Var(bin(n, F(2, 7))) == n * F(10, 49) for n in range(1, 12)))
