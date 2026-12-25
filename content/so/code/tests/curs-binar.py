from harness import *
from so import *
check(run(4, 2, 13)[0] == '13 = 11|01: p = 3, d = 1\n', 'C9:27')
check(run(16, 10, 5000)[0] == '5000 = 000100|1110001000: p = 4, d = 904\n', '5000')
check(run(16, 12, '0x3A7F')[0] == '0x3A7F = 0011|101001111111: p = 3, d = 2687\n', 'hexa')
check('nu încape' in run(4, 2, 16)[0], 'prea mare')
for _ in range(60):
    a = random.randrange(1 << 20); p, d = split(a, 1024)
    check(run(20, 10, a)[0] == f'{a} = {p:010b}|{d:010b}: p = {p}, d = {d}\n', a)
run(code=1); run(4, 4, 1, code=1)
ok('împărțirea în biți')
