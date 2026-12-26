from harness import *
m = program()
ok('toate familiile de 3 submulțimi', m['verificate'] == 16 ** 3)
# independent: măști de biți, familii de 4 submulțimi ale unei mulțimi cu 3 elemente
bun = True
for f_ in product(range(8), repeat=4):
    u, i = 0, 7
    cu, ci = 0, 7
    for a in f_: u |= a; i &= a; cu |= 7 ^ a; ci &= 7 ^ a
    bun &= (7 ^ u == ci) and (7 ^ i == cu)
ok('pe biți', bun)
ok('familia vidă', m['compl'](m['reuniune']([])) == m['intersectie']([]) == m['OMEGA'])
