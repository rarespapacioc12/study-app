from harness import *
m = program()
ok('n', (m['n1'], m['n2'], m['varianta']) == (128000, 28445, F(32, 9)))
aproape('integrala', integ(sqrt, 0, 4), 16 / 3, 1e-7)
g = lambda u: 4 * sqrt(4 * u)
aproape('varianța', integ(lambda u: g(u)**2, 0, 1) - integ(g, 0, 1)**2, 32 / 9, 1e-7)
ok('proporția', np.mean(m['erori'] < .05) >= .99)
