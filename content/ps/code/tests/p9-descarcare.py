from harness import *
m = program()
ok('margini', (m['markov'], m['cebasev'], m['interval'], m['simetrica']) == (F(2, 3), F(1, 16), F(15, 16), F(1, 32)))
# cea mai mare valoare posibilă a lui P(X >= 60), pe o grilă din [0, 200], cu media 40 și varianța 25: programare liniară
from scipy.optimize import linprog
x = np.arange(0, 201)
def maxim(ev, sim=False):
    A, b = [np.ones_like(x), x, (x - 40) ** 2], [1, 40, 25]
    if sim:
        for k in range(1, 161): A.append((x == 40 + k) * 1 - (x == 40 - k) * 1); b.append(0)
    s = linprog(-1.0 * ev(x), A_eq=np.array(A), b_eq=b, bounds=(0, 1), method='highs')
    return -s.fun
aproape('Cebâșev este atinsă', maxim(lambda x: abs(x - 40) >= 20), 1 / 16, 1e-7)
aproape('simetric, atinsă', maxim(lambda x: x >= 60, True), 1 / 32, 1e-7)
d = {F(155, 4): F(16, 17), 60: F(1, 17)}
ok('Cantelli, atinsă', E(d) == 40 and Var(d) == 25)
aproape('35 + Exp', np.mean(m['modele']['35 + Exp'] > 60), exp(-5), 4 * sqrt(exp(-5) / m['N']))
ok('toate sub margine', all(np.mean(X > 60) < 1 / 16 for X in m['modele'].values()))
