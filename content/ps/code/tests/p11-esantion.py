from harness import *
from scipy.stats import binom
m = program()
ok('a, b, d', (m['a'], m['b'], m['d']) == ((16641, 250000), (10651, 160000), (5464, 28445)))
aproape('c', m['c'], .0310, 5e-5)
def incredere(n, eps, p): return binom.cdf(floor(n * (p + eps) + 1e-9), n, p) - binom.cdf(ceil(n * (p - eps) - 1e-9) - 1, n, p)
aproape('(a) exact, p=1/2', incredere(16641, .01, .5), .99, 2e-3)
ok('(b) toate p <= 0,2', all(incredere(10651, .01, p) >= .989 for p in np.linspace(.01, .2, 39)))
aproape('(c) jumătate', incredere(4000, m['c'] / 2, .5), .95, 5e-3)
np.random.seed(2)
e = np.array([abs(np.mean(8 * np.sqrt(np.random.random(5464))) - 16 / 3) for _ in range(4000)])
aproape('(d) simulare', np.mean(e <= .05), .95, 4 * sqrt(.05 * .95 / 4000) + 1e-3)
