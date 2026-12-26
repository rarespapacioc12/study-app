from harness import *
m = program()
ex = m['exact']
ok('fracții', (ex['loterie'], ex['ambele'], ex['exact unul'], ex['niciunul']) == (F(48, 55), F(18240, 18359), F(5160, 7981), F(480, 21893)))
# independent: repartiția comună (spam, loterie, câștig)
d = {}
for s, l, c in spatiu((1, 0), (1, 0), (1, 0)):
    pl, pc = (F(4, 5), F(19, 25)) if s else (F(1, 20), F(17, 500))
    d[s, l, c] = (F(3, 10) if s else F(7, 10)) * (pl if l else 1 - pl) * (pc if c else 1 - pc)
ev = {'loterie': lambda t: t[1], 'ambele': lambda t: t[1] and t[2], 'exact unul': lambda t: t[1] + t[2] == 1,
      'doar loterie': lambda t: t[1] > t[2], 'doar câștig': lambda t: t[1] < t[2], 'niciunul': lambda t: t[1] + t[2] == 0}
for k, v in ev.items():
    pv = Pd(d, v); e_ = Pd(d, lambda t: t[0] and v(t)) / pv
    ok('exact ' + k, e_ == ex[k])
    aproape('simulat ' + k, m['simulat'][k], e_, 5 * sqrt(float(e_ * (1 - e_)) / (1e6 * float(pv))))
