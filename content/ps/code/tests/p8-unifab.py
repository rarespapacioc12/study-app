from harness import *
m = program()
ok('solutia unica', m['solutii'] == [(1, 7)])
aproape('media', integ(lambda x: x/6, 1, 7), 4); aproape('varianta', integ(lambda x: (x-4)**2/6, 1, 7), 3)
