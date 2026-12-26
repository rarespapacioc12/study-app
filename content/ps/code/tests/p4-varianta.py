from harness import *
m = program()
ok('b', m['b'] == 0)
ok('c', m['media_Z'] == 0 and m['varianta_Z'] == 1)
# (a) și (b) pe repartiții concrete, exact
import random
random.seed(2)
for i in range(200):
    v = random.sample(range(-20, 20), random.randint(1, 5)); w = [random.randint(1, 9) for _ in v]
    d = {x: F(y, sum(w)) for x, y in zip(v, w)}; mu = E(d)
    if (Var(d) == 0) != (len(v) == 1): ok('a', False)
    val = {a: E(d, lambda x: (x - a)**2) for a in (mu, mu - 1, mu + F(1, 7), F(3))}
    if any(val[a] != Var(d) + (mu - a)**2 for a in val) or min(val.values()) != val[mu]: ok('b numeric', False)
ok('a si b, 200 de repartitii', True)
