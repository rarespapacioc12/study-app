from harness import *
m = program()
for v, p, f_ in zip(m['valori'], m['prob'], m['frecvente']):
    aproape(f'frecventa {v}', f_, p, 4.5 * sqrt(p * (1 - p) / m['N']))
# capetele intervalelor: înlocuim generatorul cu valori alese
vechi = np.random.random
np.random.random = lambda n: np.array([0, .0999, .1, .4999, .5, .7999, .81, .999999])
ok('intervalele', list(m['discreta']([1, 3, 5, 8], [.1, .4, .3, .2], 8)) == [1, 1, 3, 3, 5, 5, 8, 8])
np.random.random = vechi
d = m['discreta']([7, -2, 4], [.5, .25, .25], 50_000)
aproape('valori neordonate, media', d.mean(), 4, 4.5 * sqrt(13.5 / 50_000))
