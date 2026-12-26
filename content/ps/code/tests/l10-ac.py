from harness import *
m = program()
p = 1 / pi
aproape('(a) integrala', m['p_exact'], integ(lambda t: sin(t) / 2 / pi, 0, pi), 1e-9)
s4 = 4 * sqrt(p * (1 - p) / 10**6)
aproape('(b)', m['frecventa'][-1], p, s4)
aproape('(d) frecvența', m['atinge_d'].mean(), p, s4)
aproape('(c)', m['pi_c'], pi, pi / p * s4 * 1.05)
aproape('(d)', m['pi_d'], pi, pi / p * s4 * 1.05)
# direcțiile: unitare și cu unghi uniform pe [0, pi]
for g in ('directie_cu_pi', 'directie_fara_pi'):
    c, s = m[g](200_000); u = np.arctan2(s, c) / pi
    ok(g, len(c) == 200_000 and np.allclose(c * c + s * s, 1) and abs(np.histogram(u, 10, (0, 1))[0] / 2e5 - .1).max() < 4 * sqrt(.09 / 2e5))
# altă simulare: ambele capete, în plan
np.random.seed(5)
y = 100 * np.random.random(10**6); d = .5 * np.sin(2 * pi * np.random.random(10**6))
aproape('altă simulare', np.mean(np.floor((y - d) / 2) != np.floor((y + d) / 2)), p, s4)
