from harness import *
from so import *
for m, k, r in [(4, 2, 1000), (1, 1, 100), (20, 5, 300), (50, 20, 50)] * 8:
    o, _e = run(m, k, r); check(o == f'a = {k * r}, b = {k * r}, nepotriviri = 0\n', 'ieșirea', o)
ok('scriitorii sunt exclusivi'); check(run(0, code=1)[1], 'argumente'); ok('argumente invalide')

# ---- toate intercalările ----
def W(s):
    def f(st, l):
        if st[s] <= 0: return False
        st[s] -= 1
    return f
def P(s, k=1):
    def f(st, l): st[s] += k
    return f
def intra(k):
    def f(st, l): st[k] += 1; st['maxr'] = max(st['maxr'], st['r']); st['rau'] |= st['w'] > 1 or (st['w'] and st['r'] > 0)
    return f
def iese(k):
    def f(st, l): st[k] -= 1
    return f
def primul(st, l): st['rc'] += 1; return None if st['rc'] == 1 else 3
def ultimul(st, l): st['rc'] -= 1; return None if st['rc'] == 0 else 9
cit = [W('mutex'), primul, W('rw'), P('mutex'), intra('r'), iese('r'), W('mutex'), ultimul, P('rw'), P('mutex')]
scr = [W('rw'), intra('w'), iese('w'), P('rw')]
S0 = {'mutex': 1, 'rw': 1, 'rc': 0, 'r': 0, 'w': 0, 'maxr': 0, 'rau': False}
R = interleave([cit] * 3 + [scr] * 2, S0, lambda s: (bool(s['rau']), s['rc'], s['maxr']))
check(R == {(False, 0, 1), (False, 0, 2), (False, 0, 3)}, 'cititori-scriitori', R)
ok('toate intercalările, 3 cititori și 2 scriitori: fără suprapuneri greșite, fără deadlock, până la 3 cititori deodată')
