from harness import *
for n in [0, 1, 9, 10, 11] + [5000] * 10: check(run(n)[0] == f'{n} elemente, toate in ordine\n', n)
ok('toate elementele, în ordine')
