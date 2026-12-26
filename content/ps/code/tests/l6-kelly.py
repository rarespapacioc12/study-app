from harness import *
m = program()
rep_ = lambda fr: {1 + fr * F(1, 2): F(1, 6), 1 + fr * F(1, 20): F(4, 6), 1 - fr * F(1, 2): F(1, 6)}
for fr in (F(1), F(2, 5)):
    a, g = m['medii'](float(fr)); aproape(f'aritmetica {fr}', a, E(rep_(fr))); aproape(f'geometrica {fr}', g, geo(rep_(fr)))
from scipy.optimize import minimize_scalar
u = minimize_scalar(lambda x: -(log(1 + x / 2) + 4 * log(1 + x / 20) + log(1 - x / 2)), bounds=(0, .99), method='bounded', options={'xatol': 1e-10}).x
aproape('kelly', m['kelly'], u, 1e-6); aproape('kelly numeric', m['kelly_numeric'], u, 1.1e-4)
# proporția exactă a rulărilor în pierdere: sumă după numărul de 6 și de 1 (repartiție multinomială)
from scipy.special import gammaln
a, b = np.meshgrid(np.arange(301), np.arange(301), indexing='ij'); c = 300 - a - b; o = c >= 0; a, b, c = a[o], b[o], c[o]
q = np.exp(gammaln(301) - gammaln(a + 1) - gammaln(b + 1) - gammaln(c + 1) + (a + b) * log(1 / 6) + c * log(4 / 6))
aproape('multinomiala', q.sum(), 1, 1e-9)
for fr, av in m['averi'].items():
    l = a * log(1 + fr * .5) + c * log(1 + fr * .05) + b * log(1 - fr * .5)
    pierd = q[l < 0].sum(); print('exact pierd', round(fr, 3), round(pierd, 4))
    aproape(f'pierd {fr:.2f}', np.mean(av[:, -1] < 1), pierd, 4.5 * sqrt(pierd * (1 - pierd) / 1000))
    med = (q * l).sum(); sd = sqrt((q * l * l).sum() - med**2)
    aproape(f'media log {fr:.2f}', np.log(av[:, -1]).mean(), med, 4.5 * sd / sqrt(1000))
    aproape(f'BEV^300 {fr:.2f}', exp(med), m['medii'](fr)[1]**300, 1e-6)
