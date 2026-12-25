from harness import *
from so import *
check(run('invers')[0] == 'deadlock: P0 ține S și așteaptă Q, P1 ține Q și așteaptă S\n', 'invers'); ok('ordinea inversă duce la deadlock')
for _ in range(200): check(run('ordine')[0] == 'ambele procese au terminat\n', 'ordine')
ok('aceeași ordine: fără deadlock')
check(run(code=1)[1] and run('x', code=1)[1], 'argumente'); ok('argumente invalide')

# ---- toate intercalările ----
def W(s):
    def f(st, l):
        if st[s] <= 0: return False
        st[s] -= 1
    return f
def P(s, k=1):
    def f(st, l): st[s] += k
    return f
A, B = [W('S'), W('Q'), P('S'), P('Q')], [W('Q'), W('S'), P('Q'), P('S')]; S0 = {'S': 1, 'Q': 1}; F = lambda s: 'gata'
check(interleave([A, B], S0, F) == {'deadlock', 'gata'} and interleave([A, A], S0, F) == {'gata'}, 'intercalări')
ok('toate intercalările: cursul are și execuții bune, și deadlock')
