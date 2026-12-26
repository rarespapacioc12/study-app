from harness import *
m = program()
aproape('arie', integ(lambda x: 2*x, 0, 1), 1)
aproape('b1', m['b1'], .25); aproape('b2', m['b2'], integ(lambda x: 2*x, .25, .75))
aproape('media', m['media'], integ(lambda x: 2*x*x, 0, 1)); aproape('var', m['varianta'], 1/18)
aproape('invers', m['invers'], 2)
# simulare: maximul a două uniforme are P(max <= x) = x^2
np.random.seed(1); s = np.random.random((10**6, 2)).max(axis=1)
aproape('sim media', s.mean(), m['media'], .001); aproape('sim var', s.var(), m['varianta'], .0005); aproape('sim b2', ((s > .25) & (s <= .75)).mean(), m['b2'], .002)
