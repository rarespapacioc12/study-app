from harness import *
m = program()
om = spatiu(ZAR, ZAR)
a, b, c = (lambda w: w[0] <= 3), (lambda w: 3 <= w[0] <= 5), (lambda w: w[0] + w[1] == 9)
ok('triplu', m['triplu'] == m['produs'] == F(1, 36) == P(lambda w: a(w) and b(w) and c(w), om))
ok('nicio pereche', not any(indep(om, x, y) for x, y in combinations((a, b, c), 2)))
ok('valorile', [P(lambda w: x(w) and y(w), om) for x, y in ((a, b), (a, c), (b, c))] == [F(1, 6), F(1, 36), F(1, 12)])
