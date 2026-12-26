from harness import *
m = program()
om = spatiu(range(14), range(5))   # (capitolul întrebării, varianta bifată)
c = lambda w: w[0] == 0 or w[1] == 0
ok('9/35', P(c, om) == m['p_corect'] == F(9, 35))
ok('13/18', P(lambda w: w[0] != 0, om, c) == m['p_nu_stie_corect'] == F(13, 18))
aproape('sim 1', m['sim'][0], 9/35, 0.002); aproape('sim 2', m['sim'][1], 13/18, 0.004)
