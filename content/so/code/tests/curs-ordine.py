from harness import *
from so import *
for _ in range(200): check(run()[0] == 'S1\nS2\n', 'S1 înainte de S2')
ok('200 de rulări')

# ---- toate intercalările ----
def W(s):
    def f(st, l):
        if st[s] <= 0: return False
        st[s] -= 1
    return f
def P(s, k=1):
    def f(st, l): st[s] += k
    return f
S1 = lambda st, l: st.__setitem__('o', st['o'] + '1'); S2 = lambda st, l: st.__setitem__('o', st['o'] + '2'); F = lambda s: s['o']
check(interleave([[S1, P('s')], [W('s'), S2]], {'s': 0, 'o': ''}, F) == {'12'}, 'cu semafor')
check(interleave([[S1], [S2]], {'o': ''}, F) == {'12', '21'}, 'fără semafor')
check('21' in interleave([[S1, P('s')], [W('s'), S2]], {'s': 1, 'o': ''}, F), 'pornit de la 1')
ok('toate intercalările: numai valoarea inițială 0 garantează ordinea')
