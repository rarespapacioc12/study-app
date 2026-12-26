from harness import *
m = program()
ok('74', len(m['favorabile']) == m['prin_formula'] == 74)
from math import gcd
ok('prin complementară', F(100 - sum(gcd(n, 30) == 1 for n in range(1, 101)), 100) == F(37, 50))
