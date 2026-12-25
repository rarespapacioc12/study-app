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
def bounded(i, n, de):
    def start(s, l): s['w'][i] = 1; s['cere'][i] = 0; l['key'] = 1
    def corp(b):
        def testw(s, l):                      # while (waiting[i] && key == 1)
            if not s['w'][i] or l['key'] != 1: return b + 3
        def cas(s, l):
            l['key'] = s['lock']
            if s['lock'] == 0: s['lock'] = 1
            return b + 1
        def gata(s, l): s['w'][i] = 0; l['key'] = 0
        def j0(s, l): l['j'] = (i + 1) % n
        def cauta(s, l):
            if l['j'] != i and not s['w'][l['j']]: l['j'] = (l['j'] + 1) % n; return b + 7
        def preda(s, l):
            if l['j'] == i: s['lock'] = 0
            else: s['w'][l['j']] = 0
            l['j'] = 0
        return [start, testw, cas, gata, intra(i), iese, j0, cauta, preda]
    return repeta(corp, de)
for n, k in ((1, 10), (2, 100000), (4, 20000), (16, 500)):
    check(run(n, k)[0] == f'contor = {n*k}\n', 'nicio incrementare pierdută', (n, k))
run(code=1); run(0, 5, code=1); run(17, 5, code=1)
ok('contor exact')
for n, k in ((2, 3), (3, 2)):
    r = interleave([bounded(i, n, k) for i in range(n)], stare(n, lock=0, w=[0] * n), fin, 10**6)
    check(r == {('ok', d) for d in range(n)}, 'cel mult n-1 depășiri', r)
ok('toate intercalările: excluziune mutuală, fără blocaj, cel mult n-1 depășiri')
