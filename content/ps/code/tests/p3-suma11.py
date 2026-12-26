from harness import *
m = program()
ok('minimul', m['minim'] == F(2, 11))
ok('fara radacini reale', m['radacini_reale'] == [])
ok('exemplul dependent', sum(m['comun'].values()) == 1 and all(v == F(1, 11) for v in m['sume'].values()) and len(m['sume']) == 11)
# independent: un factor real de gradul 5 are mereu o rădăcină reală, dar toate cele 10 rădăcini sunt nereale
rad = np.roots([1] * 11)
ok('10 radacini nereale', len(rad) == 10 and min(abs(rad.imag)) > 0.1)
# zaruri măsluite la întâmplare: max(P2, P12, P7) nu poate coborî la 1/11 cu min la 1/11
rng = np.random.default_rng(0)
p, q = rng.dirichlet(np.ones(6) * .5, 200_000), rng.dirichlet(np.ones(6) * .5, 200_000)
p7 = sum(p[:, i] * q[:, 5 - i] for i in range(6))
ok('P7 >= 2 sqrt(P2 P12)', bool(np.all(p7 >= 2 * np.sqrt(p[:, 0] * q[:, 0] * p[:, 5] * q[:, 5]) - 1e-12)))
