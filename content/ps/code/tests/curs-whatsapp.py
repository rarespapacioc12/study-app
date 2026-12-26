from harness import *
from scipy.stats import binom, poisson as po
m = program()
c = m['cel_putin_5']
aproape('binomial', c(lambda k: m['binomiala'](3600, k)), binom.sf(4, 3600, 1/1200), 1e-10)
aproape('binomial, 4 zecimale', binom.sf(4, 3600, 1/1200), .1847, 5e-5)
aproape('Poisson', c(m['poisson']), po.sf(4, 3), 1e-12)
aproape('forma închisă', c(m['poisson']), 1 - 16.375 * exp(-3))
