from harness import *
m = program()
ok('media', m['media_un_joc'] == F(21, 20))
aproape('geometrica', m['geometrica'], geo({F(3, 2): F(1, 2), F(3, 5): F(1, 2)}))
from scipy.stats import binom
for n, k in ((1, 1), (10, 6), (100, 56), (1000, 558)):
    p, kk = m['fara_pierdere'](n)
    ok(f'prag {n}', kk == k == ceil(n * log(1 / .6) / log(2.5)))
    aproape(f'P {n}', p, binom.sf(k - 1, n, .5), 1e-9)
# enumerare completă pentru n = 10, media averii = 1,05^10
av = [1.5**sum(w) * .6**(10 - sum(w)) for w in spatiu(*[(0, 1)] * 10)]
aproape('enumerare', sum(a >= 1 for a in av) / 1024, m['fara_pierdere'](10)[0])
aproape('media averii', sum(av) / 1024, 1.05**10)
p = float(m['fara_pierdere'](100)[0])
aproape('simulare', m['simulat'], p, 4.5 * sqrt(p * (1 - p) / 10_000))
aproape('mediana', m['mediana'], .9**50, 1e-9)
