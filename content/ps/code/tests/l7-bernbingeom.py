from harness import *
from scipy.stats import binom, geom as ge
m = program()
ok('abateri mici', all(a < .0065 for a in m['abateri'].values()))
ok('mase', all(isclose(m['masa_binomiala'](k, 10, .4), binom.pmf(k, 10, .4)) for k in range(11)) and all(isclose(m['masa_geometrica'](k, .2), ge.pmf(k, .2)) for k in range(1, 30)))
np.random.seed(7); n = 200_000
aproape('Bernoulli media', m['bernoulli'](.3, n).mean(), .3, .005)
b = m['binomiala'](10, .4, n); aproape('Bin media', b.mean(), 4, .015); aproape('Bin varianta', b.var(), 2.4, .04)
g = m['geometrica'](.2, n); aproape('Geom media', g.mean(), 5, .045); aproape('Geom varianta', g.var(), 20, .6)
ok('Geom incepe de la 1', g.min() == 1 and (m['geometrica'](1, 100) == 1).all())
ok('Bernoulli la capete', m['bernoulli'](0, 1000).sum() == 0 and m['bernoulli'](1, 1000).sum() == 1000)
