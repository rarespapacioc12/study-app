from harness import *
m = program()
s, l = m['simplu'][:, -1], m['lenes'][:, -1]
ok('forma', m['simplu'].shape == (10000, 21) and set(np.unique(np.diff(m['simplu']))) == {-1, 1} and set(np.unique(np.diff(m['lenes']))) == {-1, 0, 1})
R, Z = {-1: F(1, 2), 1: F(1, 2)}, {-1: F(1, 4), 0: F(1, 2), 1: F(1, 4)}
for nume, x, pas, v, lat in (('simplu', s, R, 20, 2), ('leneș', l, Z, 10, 1)):
    d = suma(*[pas] * 20)
    ok(f'{nume} teoretic', E(d) == 0 and Var(d) == v)
    aproape(f'{nume} media', x.mean(), 0, 4 * sqrt(v / 1e4)); aproape(f'{nume} varianța', x.var(), v, 4 * v * sqrt(2 / 1e4))
    ok(f'{nume} frecvențe', all(abs(np.mean(x == k) - p) <= 4 * sqrt(p * (1 - p) / 1e4) + 1e-3 for k, p in d.items()))
    ok(f'{nume} densitatea', all(abs(float(p) - lat * m['densitate'](k, v)) < .004 for k, p in d.items()))
