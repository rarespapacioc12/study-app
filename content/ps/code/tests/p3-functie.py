from harness import *
m = program()
om = spatiu(ZAR, ZAR)
for y in range(6): ok(f'|X-7|={y}', m['abatere'][y] == P(lambda w: abs(sum(w) - 7) == y, om))
ok('suma 1', sum(m['abatere'].values()) == 1 and len(m['abatere']) == 6)
ok('aceeasi distributie', all(P(lambda w: sum(w) == s, om) == P(lambda w: 14 - sum(w) == s, om) == m['oglindit'][s] for s in range(2, 13)))
ok('egale', m['egale'] == P(lambda w: sum(w) == 14 - sum(w), om) == F(1, 6))
