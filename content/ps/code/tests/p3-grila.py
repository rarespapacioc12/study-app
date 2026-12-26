from harness import *
m = program()
# independent: 4 situații egal probabile (3 „știe”), 5 variante bifate la întâmplare
om = spatiu(range(4), range(5))
corect = lambda w: w[0] < 3 or w[1] == 0
ok('a', P(corect, om) == m['p_corect'] == F(4, 5))
ok('b', P(lambda w: w[0] < 3, om, corect) == m['p_stie_corect'] == F(15, 16))
