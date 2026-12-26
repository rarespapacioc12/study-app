from harness import *
m = program()
q = lambda x: .5*exp(-.5*x)
aproape('media 2', integ(lambda x: x*q(x), 0, inf), 2, 1e-7)
aproape('a', m['a'], integ(q, 2, inf), 1e-8); aproape('a', m['a'], .3679, 5e-5)
aproape('mediana', integ(q, 0, float(m['mediana'])), .5, 1e-8); aproape('2 ln 2', m['mediana'], 2*log(2))
aproape('c', m['c'], integ(q, 5, inf) / integ(q, 3, inf), 1e-7); aproape('c = a', m['c'], m['a'])
