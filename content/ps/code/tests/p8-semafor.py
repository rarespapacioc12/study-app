from harness import *
m = program()
ok('valori', m['salt_in_0'] == F(1, 2) and m['peste_30'] == F(1, 4))
g = m['repartitie']
ok('F', [g(x) for x in (-1, 0, 30, 60, 61)] == [0, F(1, 2), F(3, 4), 1, 1])
aproape('sim 0', m['sim_0'], .5, .0025); aproape('sim 30', m['sim_30'], .25, .002)
for x in (0, 12, 45): aproape(f'F({x}) simulat', (m['asteptare'] <= x).mean(), g(x), .0025)
