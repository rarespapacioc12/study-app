from harness import *
check(run(4, 0.1)[0] == 'pierdut 2.44%\n', '4'); check(run(0.4, 0.1)[0] == 'pierdut 20.00%\n', '0.4'); run(code=1); run(0, 1, code=1); ok('2,44% și 20%')
