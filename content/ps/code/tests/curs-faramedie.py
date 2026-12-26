from harness import *
m = program()
ok('masa', all(m['masa_pana_la'](K) == 1 - F(1, 2**(K - 1)) for K in range(2, 40)))
ok('modul', all(m['suma_cu_modul'](K) == 2 * (K - 1) for K in (2, 10, 100)))
ok('trunchieri', m['suma_trunchiata'](50, 50) == 0 and m['suma_trunchiata'](50, 57) == 7 and m['suma_trunchiata'](9, 5) == -4)
k = m['k'].ravel(); n = k.size
for j in range(2, 7): aproape(f'P(|X|=2^{j})', np.mean(k == j), 2.0**(1 - j), 4.5 * sqrt(2.0**(1 - j) / n))
ok('mediile difera mult intre serii', float(np.ptp(m['medii'][:, -1])) > 1)
