from harness import *
import random
m = program()
ok('simbolic', m['dif_cov'] == 0 and m['dif_var'] == 0)
random.seed(1); bune = True
for _ in range(200):
    pct = {(random.randint(-5, 5), random.randint(-5, 5)): random.randint(1, 9) for _ in range(6)}
    s = sum(pct.values()); D = {k: F(v, s) for k, v in pct.items()}
    a, b, c, d = (random.randint(-4, 4) for _ in range(4))
    bune &= Cov(f(lambda t: (a*t[0]+b, c*t[1]+d), D)) == a*c*Cov(D)
    bune &= Var(D, lambda t: t[0]-t[1]) == Var(marg(D, 0)) + Var(marg(D, 1)) - 2*Cov(D)
ok('200 de repartitii la intamplare, exact', bune)
