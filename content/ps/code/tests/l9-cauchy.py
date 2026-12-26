from harness import *
from scipy.stats import kstest, cauchy as ca
m = program()
ok('Kolmogorov', kstest(m['x'], 'cauchy', args=(1, 2)).statistic < .0025)
aproape('fereastra', m['in_fereastra'], 2/pi*atan(10), .001)
aproape('mediana', np.median(m['x']), 1, .013)
teorie = np.diff(ca.cdf(m['margini'], 1, 2)) / .5
ok('histograma', abs(m['inaltimi'] - teorie).max() < .0025); ok('abatere', m['abatere'] < .004)
for v in (-3, 0, 1, 5): aproape(f'densitate({v})', m['densitate'](v, 1, 2), ca.pdf(v, 1, 2))
