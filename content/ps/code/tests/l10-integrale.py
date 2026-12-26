from harness import *
m = program(**{'REPETARI = 0.01, 0.05, 1000': 'REPETARI = 0.01, 0.05, 200'})
R = m['rezultate']
ok('n', [R[k][1] for k in 'abc'] == [50000, 200000, 123371])
aproape('exact a', R['a'][0], 1 / 3); aproape('exact c', R['c'][0], 1)
# (b), cu schimbarea v = 1/(x + 0,01), pe o rețea foarte fină (regula mijlocului)
h = (100 - 1 / 1.01) / 10**6; v = 1 / 1.01 + h * (np.arange(10**6) + .5)
I = np.sum(np.sin(v) / v**2) * h; J = np.sum(np.sin(v)**2 / v**2) * h
aproape('exact b', R['b'][0], I, 1e-6)
for k, var in (('a', 4 / 45), ('b', J - I * I), ('c', pi**2 / 8 - 1)): aproape(f'varianța {k}', R[k][3], var, 4 * 2.5 / 1000 * max(var, .3))
ok('proporții', all(R[k][2] == 1 and R[k][5] >= .99 for k in 'abc'))
