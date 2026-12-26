from harness import *
m = program()
x = np.arange(2 ** 20, dtype=np.int32)     # toate șirurile de 20 de aruncări, ca biți
c3 = x & (x >> 1) & (x >> 2); c4 = c3 & (x >> 3)
for r_, c in ((3, c3), (4, c4)):
    e_, s = m['rezultate'][r_]
    ok(f'exhaustiv r={r_}', e_ == F(int((c != 0).sum()), 2 ** 20))
    aproape(f'simulat r={r_}', s, e_, 4.5 * sqrt(float(e_ * (1 - e_)) / 10_000))
a = m['probabilitati'](6, 3)
ok('valori mici', a[:6] == [0, 0, 0, F(1, 8), F(3, 16), F(1, 4)])
