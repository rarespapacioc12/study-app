from harness import *
for n in range(0, 7):
    check(len(run(n)[0]) == n * 2**n, f'fără flush {n}'); check(len(run(n, 'flush')[0]) == 2**(n + 1) - 2, f'cu flush {n}')
check(run()[0] == '-' * 8, 'n = 2'); run(9, code=1); ok('n = 2: 8 fără fflush, 6 cu fflush')
