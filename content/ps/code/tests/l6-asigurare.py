from harness import *
m = program()
d = {13000: F(19, 20), 3000: F(1, 20)}
aproape('aritmetica', m['aritmetica'], E(d)); aproape('geometrica', m['geometrica'], geo(d), 1e-6)
ok('valori', m['cu'] == 12200 and round(m['geometrica'], 2) == 12080.98)
aproape('simulare aritmetica', m['averi'].mean(), 12500, 4.5 * sqrt(Var(d) / 10**6))
sl = sqrt(.95 * .05) * log(13 / 3)
aproape('simulare geometrica', np.log(m['averi']).mean(), log(geo(d)), 4.5 * sl / 1000)
from scipy.optimize import brentq
aproape('rezerva critica', brentq(lambda r: .95 * log(10000 + r) + .05 * log(r) - log(9200 + r), 100, 5e4), 5042.43, .01)
