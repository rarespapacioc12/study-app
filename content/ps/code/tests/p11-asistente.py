from harness import *
m = program()
aproape('z', m['z'], 8.262, 1e-3)
ok('exact', m['exact'] == Pd(bin(1500, F(1, 2)), lambda k: k >= 910))
from scipy.stats import binom, norm
aproape('exact, cu scipy', binom.sf(909, 1500, .5) * 1e17, float(m['exact']) * 1e17, 1e-4)
phi = lambda x: exp(-x * x / 2) / sqrt(2 * pi)
aproape('coada normală', norm.sf(m['z']) * 1e17, integ(lambda x: phi(x) * 1e17, m['z'], 20), 1e-3)
ok('ordinul de mărime', 1e-17 < float(m['exact']) < 1e-16 and norm.sf(m['z']) < 1e-16)
