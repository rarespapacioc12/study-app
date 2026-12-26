from harness import *
m = program()
ok('triplu', (m['triplu'], m['produs']) == (F(1, 4), F(1, 8)))
om = spatiu((0, 1), (0, 1))   # doar paritățile contează
a, b, c = (lambda w: w[0] == 0), (lambda w: w[1] == 0), (lambda w: sum(w) % 2 == 0)
ok('perechi', all(indep(om, x, y) for x, y in combinations((a, b, c), 2)))
ok('nu toate trei', not indep(om, a, b, c) and P(lambda w: a(w) and b(w) and c(w), om) == m['triplu'])
