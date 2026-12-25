from harness import *
from so import *
check(run('libm.so.6', 'sqrt', 144)[0] == 'sqrt(144) = 12\n', 'sqrt')
check(run('libm.so.6', 'cos', 0)[0] == 'cos(0) = 1\n', 'cos')
check('dlopen' in run('libinexistenta.so', 'f', 1, code=1)[1], 'biblioteca lipsă')
check('dlsym' in run('libm.so.6', 'nuexista', 1, code=1)[1], 'funcția lipsă')
run(code=1)
ok('încărcare dinamică')
