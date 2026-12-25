from harness import *
for n, k in [(4, 10000), (1, 100), (20, 2000), (50, 200)] * 8: check(run(n, k)[0] == 'total = 3000\n', 'totalul')
ok('fără deadlock, totalul se păstrează'); check(run(0, code=1)[1], 'argumente'); ok('argumente invalide')
