from harness import *
for k in range(0, 8): check(run(k)[0] == f'{2**k} procese\n', k)
check(run()[0] == '8 procese\n', 'implicit 3'); run(11, code=1); ok('2^k procese pentru k = 0..7')
