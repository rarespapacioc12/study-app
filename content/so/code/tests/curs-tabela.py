from harness import *
check(run(0, 2, 3)[0] == '5\n' and run(1, 7, 2)[0] == '3\n', 'apeluri'); ok('numărul alege funcția')
check(run(0, -4, 3)[0] == '-1\n', '-1 ca rezultat corect'); ok('-1 poate fi rezultat')
check('Invalid argument' in run(1, 7, 0, code=1)[1], 'EINVAL'); ok('EINVAL ajunge în errno')
for n in (2, -1, 999): check('not implemented' in run(n, 1, 1, code=1)[1], 'ENOSYS')
run(code=1); ok('număr în afara tabelei: ENOSYS')
