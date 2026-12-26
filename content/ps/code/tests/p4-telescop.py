from harness import *
m = program()
ok('coada', all(m['coada'](n) == F(1, n + 1) for n in range(1, 200)))
import sympy as sp
n = sp.symbols('n', positive=True, integer=True)
ok('suma 1', sp.summation(1 / (n * (n + 1)), (n, 1, sp.oo)) == 1)
h = lambda N: sum(1 / k for k in range(2, N + 2))
aproape('suma partiala E[X]', m['partiala'](lambda n: n, 1000), h(1000), 1e-9)
ok('creste ca ln N', h(10**5) > log(10**5) - 1)
ok('radical marginit', 1.85 < m['radical'] < 2 / .5 and m['radical'] < 2.6124)
# restul seriei e cel mult 2/sqrt(N): 1,858 + 0,002
aproape('E[sqrt X]', m['radical'] + 2 / 1000, 1.8600, 1e-4)
C, a, v = m['tabel'](5)
k = np.arange(1, 200_001, dtype=float)
aproape('C', C, 1 / np.sum(k**-5)); aproape('media', a, np.sum(k**-4) / np.sum(k**-5)); aproape('varianta', v, np.sum(k**-3) / np.sum(k**-5) - (np.sum(k**-4) / np.sum(k**-5))**2, 1e-8)
aproape('C, s=2', m['tabel'](2)[0], 6 / pi**2)
ok('fara medie sau varianta', m['tabel'](2)[1] is None and m['tabel'](3)[1] is not None and m['tabel'](3)[2] is None)
