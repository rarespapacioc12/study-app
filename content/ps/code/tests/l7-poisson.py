from harness import *
from scipy.stats import binom, poisson as po
m = program()
p = m['masa_poisson'](2)
ok('masa', np.allclose(p, po.pmf(range(len(p)), 2), atol=1e-12))
for k in range(9): aproape(f'frecventa {k}', m['frecvente'][k], po.pmf(k, 2), .006)
np.random.seed(5); x = m['simuleaza_poisson'](3.5, 200_000)
aproape('media 3.5', x.mean(), 3.5, .02); aproape('varianta 3.5', x.var(), 3.5, .06)
for n in (5, 15, 50): aproape(f'distanta {n}', m['distante'][n], max(abs(binom.pmf(k, n, 2/n) - po.pmf(k, 2)) for k in range(60)), 1e-10)
ok('scade', m['distante'][5] > m['distante'][15] > m['distante'][50])
