from harness import *
m = program()
q = lambda x: 6*x*(1-x)
aproape('arie', integ(q, 0, 1), 1); ok('c', m['c0'] == 6)
aproape('b1', m['b1'], integ(q, .5, 1)); aproape('b2', m['b2'], integ(q, .25, .75)); aproape('b2 = 11/16', m['b2'], 11/16)
for v in (.1, .4, .9): aproape(f'F({v})', m['F'].subs(m['x'], v), integ(q, 0, v))
aproape('media', m['media'], integ(lambda x: x*q(x), 0, 1)); aproape('var', m['varianta'], integ(lambda x: (x-.5)**2*q(x), 0, 1)); aproape('var = 1/20', m['varianta'], .05)
