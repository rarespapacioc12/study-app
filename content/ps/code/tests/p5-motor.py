from harness import *
m = program()
ok('valori', (m['media'], m['varianta'], m['b'], m['c'], m['p_doua']) == (5, 20, F(256, 625), F(256, 625), F(9, 25)))
# independent: sume din funcția de masă, tăiate la 400 de termeni
g = {k: .8**(k-1)*.2 for k in range(1, 400)}
aproape('media', E(g), m['media']); aproape('varianta', Var(g), m['varianta'])
aproape('b', Pd(g, lambda k: k >= 5), m['b'])
aproape('c', Pd(g, lambda k: k >= 15) / Pd(g, lambda k: k > 10), m['c'])
# minimul a două geometrice independente, din repartiția comună
for k in range(1, 8):
    p_min = g[k]**2 + 2 * g[k] * Pd(g, lambda j: j > k)
    aproape(f'min={k}', p_min, .64**(k-1) * .36)
aproape('sim media', m['sim_media'], 5, .02)
aproape('sim b', m['sim_b'], .4096, .0025)
aproape('sim c', m['sim_c'], .4096, .007)
aproape('sim d', m['sim_d'], 1/.36, .01)
