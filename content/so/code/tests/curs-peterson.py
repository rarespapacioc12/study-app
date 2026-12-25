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
def peterson(i, de, ordine='ft'):
    j = 1 - i
    def cere_flag(s, l): s['flag'][i] = 1; s['cere'][i] = 0
    scrieri = {'f': cere_flag, 't': pune('turn', j)}
    def corp(b):
        return [scrieri[c] for c in ordine] + [lambda s, l: None if s['flag'][j] else b + 4, lambda s, l: b + 2 if s['turn'] == j else None,
                intra(i), iese, pune('flag', 0, i)]
    return repeta(corp, de)
for k in (1, 1000, 200000): check(run(k)[0] == f'contor = {2*k}\n', 'nicio incrementare pierdută', k)
run(code=1); run(0, code=1)
ok('contor exact')
r = lambda o, a, b: interleave([peterson(0, a, o), peterson(1, b, o)], stare(2, flag=[0, 0], turn=0), fin)
check(r('ft', 3, 3) == {('ok', 0), ('ok', 1), ('ok', 2)}, 'excluziune mutuală și așteptare mărginită')
check(r('ft', 3, 0) == {('ok', 0)}, 'progres când celălalt nu vrea')
check(any(x[0] == 'incalcat' for x in r('tf', 1, 1)), 'scrierile inversate strică algoritmul')
ok('toate intercalările')
