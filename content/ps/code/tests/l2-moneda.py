from harness import *
m = program()
for nume, p in (('cinstită', 1/2), ('măsluită', 3/4)):
    c, fr, dif, tb, tv = m['rezultate'][nume]
    aproape(nume + ' 10000', c / 10_000, p, 4.5 * sqrt(p * (1 - p) / 10_000))
    aproape(nume + ' 10^6', fr, p, 4.5 * sqrt(p * (1 - p) / 1e6))
    ok(nume + ' vectorizat mai rapid', tv < tb)
# diferența crește ca √n: media lui |capete - n/2| pe multe repetări, față de √(n/(2π))
rng = np.random.default_rng(5)
for n in (100, 10_000):
    d = np.abs(rng.binomial(n, 0.5, 200_000) - n / 2).mean()
    aproape(f'media |capete - n/2| la n={n}', d / sqrt(n / (2 * pi)), 1, 0.02)
