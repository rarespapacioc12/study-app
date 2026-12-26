from harness import *
m = program()
ok('n', (m['b'], m['c1'], m['c2'], m['d']) == (1000, 4000, 2000, 360))
ok('formula din ps.py', m['b'] == n_ceb('1/4', '0.05', '0.1') and m['d'] == n_ceb('0.09', '0.05', '0.1'))
# media și varianța mediei empirice, exact, pentru n mic
for p in (F(1, 10), F(1, 2)):
    d = f(lambda k: F(k, 7), bin(7, p))
    ok(f'E și Var, p={p}', (E(d), Var(d)) == (p, p * (1 - p) / 7))
# probabilitatea exactă, cu binomiala, pe o grilă de p
from scipy.stats import binom
def incredere(n, eps, p): k = np.arange(n + 1); return binom.pmf(k, n, p)[abs(k / n - p) < eps - 1e-12].sum()
ok('(b) garantat', min(incredere(1000, .05, p) for p in np.linspace(.01, .99, 99)) >= .9)
ok('(d) garantat', min(incredere(360, .05, p) for p in np.linspace(.001, .1, 100)) >= .9)
aproape('simularea, p=0,5', np.mean(abs(m['medii'] - .5) < .05), incredere(1000, .05, .5), 4 * sqrt(.0025 / 5000))
