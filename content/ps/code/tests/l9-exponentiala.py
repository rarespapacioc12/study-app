from harness import *
from scipy.stats import kstest
m = program()
aproape('media', m['x'].mean(), 1/1.5, .003); aproape('varianta', m['x'].var(), 1/2.25, .006)
ok('pozitive', m['x'].min() >= 0)
ok('Kolmogorov', kstest(m['x'], 'expon', args=(0, 1/1.5)).statistic < .0025)
# înălțimile teoretice, din integrala densității pe fiecare bară
teorie = [integ(lambda t: 1.5*exp(-1.5*t), a, b) / (b-a) for a, b in zip(m['margini'], m['margini'][1:])]
ok('histograma', abs(m['inaltimi'] - teorie).max() < .0055); ok('abatere', m['abatere'] < .0075)
