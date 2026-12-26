from harness import *
m = program()
aproape('exact, cu fracții', m['an'], 1 - F(499, 500) ** 365, 1e-12)
aproape('valoarea', m['an'], 0.5184, 5e-5)
aproape('suma peste seara primului accident', m['an'], sum((499/500) ** (k - 1) / 500 for k in range(1, 366)), 1e-12)
ok('pragul', m['cel_putin_unul'](m['prag']) >= 0.5 > m['cel_putin_unul'](m['prag'] - 1))
