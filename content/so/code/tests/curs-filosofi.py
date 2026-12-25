from harness import *
from so import *
check(run('naiv')[0] == 'filosofi blocați: 5 din 5\n', 'naiv'); ok('toți cei 5 rămân blocați')
for r in [1000, 1, 5000] * 15: check(run('ordonat', r)[0] == f'mese servite: {5 * r}\n', 'ordonat')
ok('ordinea crescătoare: toți mănâncă'); check(run(code=1)[1] and run('x', code=1)[1], 'argumente'); ok('argumente invalide')

# ---- toate intercalările ----
def W(s):
    def f(st, l):
        if st[s] <= 0: return False
        st[s] -= 1
    return f
def P(s, k=1):
    def f(st, l): st[s] += k
    return f
def masa(ordonat):
    out = []
    for i in range(5):
        a, b = i, (i + 1) % 5
        if ordonat: a, b = min(a, b), max(a, b)
        out.append([W(f'c{a}'), W(f'c{b}'), P(f'c{a}'), P(f'c{b}')])
    return interleave(out, {f'c{i}': 1 for i in range(5)}, lambda s: 'gata')
check(masa(False) == {'gata', 'deadlock'} and masa(True) == {'gata'}, 'filosofi'); ok('toate intercalările cu 5 filosofi: algoritmul din curs poate da deadlock, cel ordonat nu')
