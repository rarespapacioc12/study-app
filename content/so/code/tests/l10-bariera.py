from harness import *
from so import *

def verifica(out, n):
    L = out.splitlines(); check(L[0] == f'NTHRS={n}', 'antetul', out)
    check(sorted(L[1:n + 1]) == sorted(f'{i} reached the barrier' for i in range(n)), 'întâi ajung toate', out)
    check(sorted(L[n + 1:]) == sorted(f'{i} passed the barrier' for i in range(n)), 'apoi trec toate', out)
for _ in range(100): verifica(run()[0], 5)
ok('exemplul din laborator, de 100 de ori')
for n in [1, 2, 3, 50, 200] * 5: verifica(run(n)[0], n)
ok('de la 1 la 200 de fire')
check(run(0, code=1)[1] and run(-3, code=1)[1], 'argumente invalide'); ok('argumente invalide')

# ---- toate intercalările ----
def W(s):
    def f(st, l):
        if st[s] <= 0: return False
        st[s] -= 1
    return f
def P(s, k=1):
    def f(st, l): st[s] += k
    return f
def fir(N, runde, reset):
    """Un fir care trece de `runde` ori; la trecere verifică dacă toți ajunseseră în runda aceea."""
    pasi = []
    for r in range(runde):
        b = len(pasi)
        def sosit(st, l, r=r): st[f'a{r}'] += 1
        def numara(st, l, b=b):
            st['c'] += 1; ultim = st['c'] == N
            if ultim and reset: st['c'] = 0
            st['m'] += 1
            return b + 3 if ultim else b + 4
        def trece(st, l, r=r):
            if st[f'a{r}'] < N: st['rau'] = 1
        pasi += [sosit, W('m'), numara, lambda st, l, b=b: (st.__setitem__('s', st['s'] + N - 1), b + 5)[1], W('s'), trece]
    return pasi
st = lambda r: {'m': 1, 's': 0, 'c': 0, 'rau': 0, **{f'a{i}': 0 for i in range(r)}}
F = lambda s: s['rau']
for N in (2, 3): check(interleave([fir(N, 1, False)] * N, st(1), F) == {0}, 'o singură folosire')
ok('toate intercalările, 2 și 3 fire: nimeni nu trece prea devreme și nu există deadlock')
R = interleave([fir(2, 2, True)] * 2, st(2), F)
check('deadlock' in R, 'refolosirea naivă este greșită', R); ok('dacă doar resetăm contorul, un fir rapid poate lua permisiunea altuia: deadlock')
