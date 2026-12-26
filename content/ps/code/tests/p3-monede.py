from harness import *
m = program()
ok('valorile', (m['a'], m['b'], m['c'], m['d'], m['e']) == (F(3, 5), F(2, 3), F(5, 6), F(4, 5), F(21, 40)))
ok('dependente', m['p_c1c2'] == F(1, 2) and m['p_c1'] ** 2 == F(9, 25))
# verificare independentă: enumerarea tuturor alegerilor și aruncărilor, cu fețele monedelor numerotate
monede = ['CC', 'CC', 'PP', 'CP', 'CP']
om = [(i, x, y, j, z) for i in range(5) for x in (0, 1) for y in (0, 1) for j in range(5) if j != i for z in (0, 1)]
sus = lambda i, x: monede[i][x] == 'C'
jos = lambda i, x: monede[i][1 - x] == 'C'
ok('a', P(lambda w: jos(w[0], w[1]), om) == m['a'])
ok('b', P(lambda w: jos(w[0], w[1]), om, lambda w: sus(w[0], w[1])) == m['b'])
ok('c', P(lambda w: jos(w[0], w[2]), om, lambda w: sus(w[0], w[1])) == m['c'])
v = lambda w: sus(w[0], w[1]) and sus(w[0], w[2])
ok('d', P(lambda w: jos(w[0], w[2]), om, v) == m['d'])
ok('e', P(lambda w: sus(w[3], w[4]), om, v) == m['e'])
