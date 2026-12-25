from harness import *
from so import *
def intra(i):
    # intră în SC: numără cine e înăuntru și de câte ori a fost depășit cel care așteaptă
    def f(s, l):
        s['in'] += 1
        if s['in'] > 1: s['rau'] = 1
        for k in range(len(s['cere'])):
            if k != i and s['cere'][k] >= 0:
                s['cere'][k] += 1; s['dep'] = max(s['dep'], s['cere'][k])
        s['cere'][i] = -1
    return f
def iese(s, l): s['in'] -= 1
def cere(i):
    def f(s, l): s['cere'][i] = 0
    return f
def pune(v, x, i=None):
    def f(s, l):
        if i is None: s[v] = x
        else: s[v][i] = x
    return f
def stare(n, **k): return {'in': 0, 'rau': 0, 'dep': 0, 'cere': [-1] * n, **k}
def repeta(corp, de):
    # corp(b) întoarce pașii unei treceri care începe la indicele b
    p = []
    for _ in range(de): p += corp(len(p))
    return p
def fin(s): return ('incalcat' if s['rau'] else 'ok', s['dep'])
def alternare(i, de):
    j = 1 - i
    return repeta(lambda b: [cere(i), lambda s, l: False if s['turn'] == j else None, intra(i), iese, pune('turn', j)], de)
for k in (1, 2, 50, 3000): check(run(k)[0] == '01' * k + '\n', 'alternanță strictă', k)
run(code=1); run(0, code=1)
ok('intrările alternează strict')
def r(a, b): return interleave([alternare(0, a), alternare(1, b)], stare(2, turn=0), fin)
check(r(3, 3) == {('ok', 0), ('ok', 1)}, 'excluziune mutuală, cel mult o depășire')
check(r(3, 1) == {'deadlock'} and r(2, 0) == {'deadlock'}, 'progres încălcat')
ok('toate intercalările: excluziune mutuală da, progres nu')
