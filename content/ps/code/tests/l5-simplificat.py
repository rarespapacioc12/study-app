from harness import *
m = program()
aproape('BEV[X]', m['bev'](m['CASTIG']), (1 * 2 * 6 * 22 * 200 * 10**6)**(1 / 6), 1e-6)
aproape('E[X]', m['CASTIG'].mean(), F(1000231, 6), 1e-6)
aproape('faliment 50000 = 25/36', m['scump'], F(25, 36), 4.5 * sqrt(25 / 36 * 11 / 36 / 10_000))
ok('faliment BEV = 0', m['ieftin'] == 0)
from scipy.optimize import brentq
u = brentq(lambda a: sum(log((1 - a) * 1e5 + c) for c in (1, 2, 6, 22, 200, 1e6)) / 6 - log(1e5), 0, 1)
aproape('alfa', m['alfa'], u, 1e-9); aproape('alfa 4 zecimale', m['alfa'], 0.3771, 5e-5)
