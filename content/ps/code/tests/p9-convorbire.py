from harness import *
m = program()
l = log(2); q = lambda x: l*exp(-l*x)
for nume, t in (('g1', 1), ('g2', 2), ('g3', 3), ('g_jum', .5)): aproape(nume, m[nume], integ(q, t, inf), 1e-8)
aproape('lambda', m['lam'], l); aproape('media', m['media'], integ(lambda x: x*q(x), 0, inf), 1e-7); aproape('media', m['media'], 1.4427, 5e-5)
