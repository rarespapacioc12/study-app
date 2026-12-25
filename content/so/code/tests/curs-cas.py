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
def tas(i, de):
    def f(s, l):
        if s['lock']: return False
        s['lock'] = 1
    return repeta(lambda b: [cere(i), f, intra(i), iese, pune('lock', 0)], de)
for n, k in ((1, 10), (2, 100000), (4, 20000), (16, 500)):
    check(run(n, k)[0] == f'contor = {n*k}\n', 'nicio incrementare pierdută', (n, k))
run(code=1); run(0, 5, code=1); run(17, 5, code=1)
ok('contor exact')
for k in (1, 2, 3, 5):
    r = interleave([tas(0, k), tas(1, 1)], stare(2, lock=0), fin)
    check(r == {('ok', d) for d in range(k + 1)}, 'P1 poate fi depășit de oricâte ori', r)
check(interleave([tas(0, 3), []], stare(2, lock=0), fin) == {('ok', 0)}, 'progres')
ok('excluziune mutuală și progres da, așteptare mărginită nu')
