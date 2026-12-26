from harness import *
m = program()
ok('momente', (m['medie'], m['varianta']) == (F(3, 10), F(17, 200)))
sf = {0: F(3, 10), 1: F(4, 10), 2: F(2, 10), 4: F(1, 10)}
aproape('exact, cu fracții', m['exact'](100), Pd(suma(*[sf] * 100), lambda s: s >= 100), 1e-10)
ok('(a)', m['exact'](100) >= .95 and m['tlc'](100) >= .95)
ok('(b)', (m['n_tlc'], m['n_exact']) == (56, 50))
np.random.seed(3)
S = np.random.choice([0, 1, 2, 4], p=[.3, .4, .2, .1], size=(20000, 56)).sum(axis=1)
aproape('simulare n=56', np.mean(S >= 56), m['exact'](56), 4 * sqrt(.09 / 20000))
