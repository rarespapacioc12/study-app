from harness import *
m = program()
aproape('a', m['a'], 2/3); aproape('b', m['media'], integ(lambda x: max(x, 1-x), 0, .5) + integ(lambda x: max(x, 1-x), .5, 1)); aproape('b = 3/4', m['media'], .75)
aproape('sim a', m['sim_a'], 2/3, .002); aproape('sim b', m['sim_media'], .75, .001)
# L este uniform pe [1/2, 1]
for v in (.6, .8, .95): aproape(f'P(L<={v})', (m['L'] <= v).mean(), (v-.5)/.5, .0025)
