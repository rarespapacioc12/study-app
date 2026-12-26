from harness import *
from scipy.stats import binom, poisson as po
m = program()
aproape('lambda', m['lam'], 5)
for k in (0, 1, 2, 9, 10):
    aproape(f'bin {k}', m['binomiala'](k), binom.pmf(k, 4000, 1/800), 1e-10)
    aproape(f'poisson {k}', m['poisson'](k), po.pmf(k, 5), 1e-12)
aproape('P(X=10)', m['poisson'](10), .0181, 5e-5)
aproape('P(X<3)', m['cel_mult'](m['poisson'], 2), 18.5 * exp(-5))
ok('rezerve', m['rezerve'](m['binomiala']) == m['rezerve'](m['poisson']) == 9 == po.ppf(.95, 5) == binom.ppf(.95, 4000, 1/800))
