from harness import *
for n, k in [(3, 1000), (1, 10), (8, 2000), (20, 200)] * 10:
    o, _e = run(n, k)
    vrem = [f'value = {-i - 1}' for i in range(n)] + [f'intră firul {i}' for i in range(n)] + ['value = 1', f'contor = {n * k}']
    check(o.splitlines() == vrem, 'ieșirea', o)
ok('valori negative = câți așteaptă; ordinea sosirii; excludere mutuală')
check(run(0, code=1)[1], 'argumente'); ok('argumente invalide')
