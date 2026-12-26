from harness import *
from math import perm
m = program()
for N, (p, fr) in m['rezultate'].items():
    e_ = 1 - F(perm(365, N), 365 ** N)
    aproape(f'exact {N}', p, e_, 1e-12)
    aproape(f'simulat {N}', fr, e_, 4.5 * sqrt(float(e_ * (1 - e_)) / 50_000) + 1e-5)
ok('23 este primul peste 1/2', m['exact'](22) < 0.5 < m['exact'](23))
