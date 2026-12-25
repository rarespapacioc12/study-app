from harness import *
from so import *
for n, p, c, e in [(5, 1, 1, 1000), (1, 3, 3, 300), (3, 5, 2, 500), (10, 2, 20, 500), (100, 10, 10, 200)] * 6:
    o, _e = run(n, p, c, e); m = re.fullmatch(r'consumate = (\d+), suma = (\d+), maxim în buffer = (\d+)\n', o)
    check(m and int(m[1]) == p * e and int(m[2]) == p * e * (e + 1) // 2 and 1 <= int(m[3]) <= n, 'ieșirea', o)
ok('nimic pierdut, nimic dublat, bufferul nu depășește n'); check(run(code=1)[1] and run(0, 1, 1, 1, code=1)[1], 'argumente'); ok('argumente invalide')

# ---- toate intercalările ----
def W(s):
    def f(st, l):
        if st[s] <= 0: return False
        st[s] -= 1
    return f
def P(s, k=1):
    def f(st, l): st[s] += k
    return f
def pune(st, l): st['cate'] += 1; st['max'] = max(st['max'], st['cate'])
def ia(st, l): st['rau'] += st['cate'] == 0; st['cate'] -= 1
bun = ([W('empty'), W('mutex'), pune, P('mutex'), P('full')], [W('full'), W('mutex'), ia, P('mutex'), P('empty')])
rau = ([W('mutex'), W('empty'), pune, P('mutex'), P('full')], bun[1])
def tot(prog, n, k): return interleave([prog[0]] * k + [prog[1]] * k, {'mutex': 1, 'full': 0, 'empty': n, 'cate': 0, 'max': 0, 'rau': 0}, lambda s: (s['cate'], s['max'] <= n, s['rau']))
check(tot(bun, 1, 3) == {(0, True, 0)} and tot(bun, 2, 3) == {(0, True, 0)}, 'soluția din curs')
check('deadlock' in tot(rau, 1, 2), 'ordinea inversată'); ok('toate intercalările: soluția din curs este corectă, iar wait(mutex) înainte de wait(empty) poate da deadlock')
inv = ([W('empty'), W('mutex'), pune, P('full'), P('mutex')], [W('full'), W('mutex'), ia, P('empty'), P('mutex')])
check(tot(inv, 1, 3) == {(0, True, 0)}, 'ordinea lui signal'); ok('ordinea celor două signal nu strică nimic')
