from harness import *
m = program()
om = spatiu(ZAR, ZAR)
A = lambda w: abs(w[0] - w[1]) in (0, 2)
ok('P(A)', m['p_a'] == P(A, om) == F(7, 18))
ok('condiționate', all(m['p_cond'][i] == P(A, om, lambda w: w[0] == i) for i in ZAR))
ok('3 și 4', m['cresc'] == [3, 4] and m['p_cond'][3] == F(1, 2))
ok('probabilitate totală', sum(m['p_cond'].values()) / 6 == F(7, 18))
