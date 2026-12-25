from harness import *
from so import *
for r in [1000, 1, 5000] * 10: check(run(r)[0] == f'mese servite: {5 * r}, vecini care au mâncat simultan: 0\n', 'ieșirea')
ok('toți mănâncă, vecinii niciodată simultan'); check(run(0, code=1)[1], 'argumente'); ok('argumente invalide')

T, H, E = 0, 1, 2
def test(s, i):
    if s[(i + 4) % 5] != E and s[i] == H and s[(i + 1) % 5] != E: s[i] = E
def fil(i):
    def pick(st, l): st['s'][i] = H; test(st['s'], i)
    def manca(st, l):
        if st['s'][i] != E: return False
        st['rau'] |= E in (st['s'][(i + 1) % 5], st['s'][(i + 4) % 5])
    def put(st, l): st['s'][i] = T; test(st['s'], (i + 4) % 5); test(st['s'], (i + 1) % 5)
    return [pick, manca, put] * 2
check(interleave([fil(i) for i in range(5)], {'s': [T] * 5, 'rau': False}, lambda s: s['rau']) == {False}, 'monitorul')
ok('toate intercalările, 5 filosofi a câte 2 mese: fără deadlock, fără vecini care mănâncă simultan')
s = [T] * 5
def pick(i): s[i] = H; test(s, i)
def put(i): s[i] = T; test(s, (i + 4) % 5); test(s, (i + 1) % 5)
pick(0); pick(1); vechi = None
for _ in range(100):
    pick(2); put(0); check(s[1] == H, 'înfometare'); pick(0); put(2); check(s[1] == H and s[0] == E, 'înfometare')
ok('starvation: 0 și 2 alternează, iar 1 rămâne HUNGRY oricât')
