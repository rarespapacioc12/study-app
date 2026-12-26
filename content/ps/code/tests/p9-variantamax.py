from harness import *
m = program()
ok('numărul de repartiții', len(m['repartitii']) == comb(16, 4))
ok('(a)', 'toate: True' in m['iesire'])
ok('(b) doar Bernoulli(1/2)', m['maxime'] == [{F(0): F(1, 2), F(1): F(1, 2)}])
ok('(c)', max(map(m['varianta'], m['mutate'])) == F(49, 4))
ok('varianta, cu ps.py', all(m['varianta'](d) == Var(d) for d in m['repartitii'][::50]))
# variabile continue pe [0, 1]: densitatea (k+1)x^k
for k in range(5):
    mu, m2 = F(k + 1, k + 2), F(k + 1, k + 3)
    aproape(f'E[X²], k={k}', integ(lambda x: (k + 1) * x**(k + 2), 0, 1), m2)
    ok(f'continuă, k={k}', m2 - mu**2 <= mu * (1 - mu) <= F(1, 4))
