from harness import *
m = program()
for (n, k), (pa, sc) in m['rezultate'].items():
    e_ = float(m['exact'](n, k))
    aproape(f'păstrezi {n},{k}', pa, 1 / n, 4.5 * sqrt((1 / n) * (1 - 1 / n) / 1e5))
    aproape(f'schimbi {n},{k}', sc, e_, 4.5 * sqrt(e_ * (1 - e_) / 1e5))
# independent: enumerarea exactă a jocului (mașina, ușile deschise, noua ușă), jucătorul alege ușa 0
def enum(n, k):
    p = F(0)
    for car in range(n):
        op = [d for d in range(1, n) if d != car]
        for des in combinations(op, k):
            rest = [d for d in range(1, n) if d not in des]
            p += F(1, n) * F(1, comb(len(op), k)) * F(rest.count(car), len(rest))
    return p
ok('enumerare', all(enum(n, k) == m['exact'](n, k) for n in range(3, 8) for k in range(1, n - 1)))
ok('schimbarea e mereu mai bună', all(m['exact'](n, k) > F(1, n) for n in range(3, 40) for k in range(1, n - 1)))
# ușa 3 deschisă, știind că am ales 1 (gazda alege la întâmplare între două capre)
ok('numerele din enunț', bayes(['1/3', '1/3', '1/3'], ['1/2', 1, 0], 1) == F(2, 3))
