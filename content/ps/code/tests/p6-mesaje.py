from harness import *
m = program()
ok('lambda', m['solutii'] == [2])
aproape('P(X=1)=P(X=2)', poisson(2, 1), poisson(2, 2))
d = {k: poisson(2, k) for k in range(80)}
aproape('media', E(d), m['media']); aproape('var', Var(d), m['varianta']); aproape('E[X^2]', E(d, lambda x: x*x), m['moment2'])
ok('raport', m['raport'].equals(m['lam'] / m['n']))
for l, mod in ((2, [1, 2]), (3.5, [3])):
    v = [poisson(l, k) for k in range(40)]
    ok(f'mod {l}', [k for k in range(40) if isclose(v[k], max(v))] == mod)
ok('moduri', m['moduri'](2) == [1, 2] and m['iesire'].strip().endswith('[3]'))
