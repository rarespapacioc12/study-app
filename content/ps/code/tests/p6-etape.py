from harness import *
m = program()
# independent: un vector concret cu aceste medii, abateri și corelații, X = 3 ± 2, Y = 5 ± 1
for r_, vt, vd in ((F(1, 2), 7, 3), (F(0), 5, 5), (F(-1, 2), 3, 7)):
    d = {(3+2*s, 5+t): (1 + s*t*r_) / 4 for s in (-1, 1) for t in (-1, 1)}
    aproape(f'rho {r_}', rho(d), r_)
    ok(f'Var {r_}', Var(d, sum) == vt == m['var_suma'](r_) and Var(d, lambda t: t[1]-t[0]) == vd == m['var_diferenta'](r_))
    ok(f'Cov si medii {r_}', Cov(d) == m['cov'](r_) and E(d, sum) == 8 and E(d, lambda t: t[1]-t[0]) == 2)
