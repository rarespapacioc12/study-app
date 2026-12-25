from harness import *
check(run(1, 2, 3, 4)[0] == 'Suma: 10\n', '10'); check(run(5, -8)[0] == 'Suma: -3\n', '-3'); check(run()[0] == 'Suma: 0\n', 'listă goală')
check(run(*range(1, 20001))[0] == f'Suma: {20000 * 20001 // 2}\n', 'peste capacitatea pipe-ului'); ok('sume, listă goală, 20000 de numere')
check('numar gresit' in run(1, 'x', code=1)[1], 'argument greșit'); ok('argument greșit')
