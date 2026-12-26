from harness import *
m = program()
om = spatiu(range(1, 5), range(1, 5))   # a doua aruncare există mereu, dar se numără doar după 1 sau 2
s = lambda w: w[0] + (w[1] if w[0] <= 2 else 0)
ok('9/16', P(lambda w: s(w) >= 4, om) == m['p'] == F(9, 16))
ok('condiționate', all(P(lambda w: s(w) >= 4, om, lambda w: w[0] == i) == m['p_cond'][i] for i in range(1, 5)))
