from harness import *
o, _ = run(); l = o.splitlines()
check(len(l) == 7 and l[-1] == '4 din 6 ordini sunt gresite', 'numărul de ordini', o)
check('P0:load P0:store P1:load P1:store -> 2615 2616' in l and 'P0:load P1:load P0:store P1:store -> 2615 2615 ACELASI PID' in l, 'ordini cunoscute', o)
ok('doar ordinile seriale dau pid-uri diferite')
