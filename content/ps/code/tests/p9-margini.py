from harness import *
m = program()
for a in (2, 3, 5):
    aproape(f'exact {a}', m['exact'](a), integ(lambda x: exp(-x), a, inf), 1e-9)
    ok(f'margini {a}', m['exact'](a) <= min(m['markov'](a), m['cebasev'](a)))
ok('a = 2', (m['markov'](2), m['cebasev'](2)) == (0.5, 1.0))
p = float(m['prag'])
aproape('prag', p, 2.618, 1e-3)
g = np.linspace(1.001, 30, 200_000)
ok('semnul, pe o grilă', np.array_equal(m['cebasev'](g) < m['markov'](g), g > p))
