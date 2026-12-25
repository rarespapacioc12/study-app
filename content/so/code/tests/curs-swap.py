from harness import *
from so import *
check(run(100, 100, 50)[0] == 'swap out: 2000 ms\nswap in: 2000 ms\ntotal: 4000 ms\n', 'C9:54')
check(run(30, 100, 50)[0] == 'swap out: 600 ms\nswap in: 2000 ms\ntotal: 2600 ms\n', 'doar memoria folosită')
check(run(256, 64, 128, 8)[0] == 'swap out: 2008 ms\nswap in: 508 ms\ntotal: 2516 ms\n', 'cu latență')
check('total: 0.46875 ms' in run(0.01171875, 0.01171875, 50)[0] and 'total: 0.78125 ms' in run(0.01953125, 0.01953125, 50)[0], 'pe pagini')
run(code=1); run(1, 1, 0, code=1)
ok('timpul de swap')
