from harness import *
m = program()
aproape('BEV[X] = 2^5', m['bev'](m['castig']), 32, 1e-6)
aproape('prob', m['prob'].sum(), 1, 1e-12)
# independent: verificăm ecuația direct, cu altă sumare, și monotonia
for w, c in zip(m['averi'], m['preturi']):
    s = sum((5 / 6)**j / 6 * log(w - c + 2.0**j) for j in range(400))
    aproape(f'ecuatia w={w}', s, log(w), 1e-9)
for w, c in ((50, 47.30), (100, 85.05), (1000, 540.77), (10_000, 3181.70), (100_000, 18056.97), (1_000_000, 100619.69)): aproape(f'pret {w}', m['pret_maxim'](w), c, 0.006)
ok('w = 32 da tot', abs(m['pret_maxim'](32) - 32) < 1e-3)
