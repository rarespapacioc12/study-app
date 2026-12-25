from harness import *
for n, r in [(5, 2), (1, 3), (5, 200), (30, 20)] * 8: check(run(n, r)[0].split() == [str(i) for i in range(n)] * r, 'ordinea')
ok('firele lucrează strict pe rând'); check(run(0, code=1)[1], 'argumente'); ok('argumente invalide')
