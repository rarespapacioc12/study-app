from harness import *
from so import *

def verifica(out, n, runde):
    L = out.splitlines(); check(L[0] == f'NTHRS={n}' and len(L) == 1 + 2 * n * runde, 'numărul de linii', out)
    ajuns, trecut = [0] * n, [0] * n
    for l in L[1:]:
        m = re.fullmatch(r'(\d+) (reached|passed) the barrier', l); check(m, 'formatul', l); i = int(m[1])
        if m[2] == 'reached': ajuns[i] += 1
        else:
            trecut[i] += 1; check(min(ajuns) >= trecut[i], 'a trecut înainte să ajungă toți', out)
    check(ajuns == trecut == [runde] * n, 'toți au trecut de fiecare dată', out)
for _ in range(80): verifica(run()[0], 5, 1)
ok('o singură trecere, de 80 de ori')
for n, r in [(1, 10), (2, 500), (5, 200), (20, 50), (100, 5)] * 4: verifica(run(n, r)[0], n, r)
ok('bariera refolosită')
check(run(0, code=1)[1] and run(3, 0, code=1)[1], 'argumente invalide'); ok('argumente invalide')

# ---- toate intercalările, cu treziri false ----
def fir(k, N, runde, tip):
    pasi = []
    for r in range(runde):
        b = len(pasi)
        def sosit(st, l, r=r): st[f'a{r}'] += 1
        def intra(st, l, b=b):          # lock, numără; ultimul deschide
            if st['m']: return False
            l['g'] = st['g']; st['c'] += 1
            if st['c'] == N: st['c'] = 0; st['g'] += 1; st['w'] = []; return b + 4
            st['m'] = 1
        def wait(st, l): st['w'].append(k); st['m'] = 0
        def trezit(st, l, b=b):         # semnalat, sau trezire falsă (cel mult una în total)
            if st['m']: return False
            if k in st['w']:
                if st['fals'] == 0: return False
                st['fals'] -= 1; st['w'].remove(k)
            if tip == 'while' and l['g'] == st['g']: st['m'] = 1; return b + 2
        def trece(st, l, r=r):
            if st[f'a{r}'] < N: st['rau'] = 1
        pasi += [sosit, intra, wait, trezit, trece]
    return pasi
def tot(N, runde, tip, false_): return interleave([fir(k, N, runde, tip) for k in range(N)], {'m': 0, 'c': 0, 'g': 0, 'w': [], 'fals': false_, 'rau': 0, **{f'a{i}': 0 for i in range(runde)}}, lambda s: s['rau'])
check(tot(2, 2, 'while', 1) == {0} and tot(3, 2, 'while', 1) == {0}, 'while')
check(1 in tot(2, 1, 'if', 1) and tot(2, 1, 'if', 0) == {0}, 'if')
ok('toate intercalările: while rezistă la o trezire falsă, if nu')
