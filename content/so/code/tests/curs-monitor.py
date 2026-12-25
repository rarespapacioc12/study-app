from harness import *
from so import *
for n, k in [(3, 1000), (1, 500), (10, 200), (30, 50)] * 6:
    o, _e = run(n, k); check(o == f'suma = {n * k * (k + 1) // 2}, greșeli = 0, activ maxim = 1\n', 'ieșirea', o)
ok('un singur fir activ în monitor')
check(run(0, code=1)[1], 'argumente'); ok('argumente invalide')

# ---- toate intercalările ----
def W(s):
    def f(st, l):
        if st[s] <= 0: return False
        st[s] -= 1
    return f
def P(s, k=1):
    def f(st, l): st[s] += k
    return f
def activ(st, d): st['act'] += d; st['max'] = max(st['max'], st['act'])
def lasa(st): activ(st, -1); st['next' if st['nc'] > 0 else 'mutex'] += 1
def proc(asteapta, anunta, plin):   # plin = starea cerută bufferului înainte
    def intra(st, l):
        if W('mutex')(st, l) is False: return False
        activ(st, 1)
    def test(st, l): return 5 if st['ocupat'] == plin else None
    def w1(st, l): st[asteapta + 'c'] += 1; lasa(st)
    def w2(st, l):
        if W(asteapta)(st, l) is False: return False
        activ(st, 1)
    def w3(st, l): st[asteapta + 'c'] -= 1
    def lucru(st, l): st['rau'] += st['ocupat'] != plin; st['ocupat'] = 1 - plin
    def s1(st, l):
        if st[anunta + 'c'] == 0: return 9
        st['nc'] += 1; activ(st, -1); st[anunta] += 1
    def s2(st, l):
        if W('next')(st, l) is False: return False
        activ(st, 1)
    def s3(st, l): st['nc'] -= 1
    def iese(st, l): lasa(st)
    return [intra, test, w1, w2, w3, lucru, s1, s2, s3, iese]
S0 = {'mutex': 1, 'next': 0, 'nc': 0, 'g': 0, 'gc': 0, 'p': 0, 'pc': 0, 'ocupat': 0, 'act': 0, 'max': 0, 'rau': 0}
for n in (1, 2, 3):
    R = interleave([proc('g', 'p', 0)] * n + [proc('p', 'g', 1)] * n, S0, lambda s: (s['max'], s['rau'], s['ocupat'], s['mutex'], s['next']))
    check(R == {(1, 0, 0, 1, 0)}, 'monitorul', R)
ok('toate intercalările cu până la 3 perechi: un singur proces activ, if este suficient, fără deadlock')
