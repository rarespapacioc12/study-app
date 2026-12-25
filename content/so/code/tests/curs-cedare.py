from harness import *
for k in [10000, 1, 50000] * 10: check(run(k)[0] == f'lucrate = {2 * k}\n', 'numărul')
ok('ordine inversă, dar fără deadlock'); check(run(0, code=1)[1], 'argumente'); ok('argumente invalide')
