from harness import *
from so import *
check(run(200)[0] == 'pierdute: 100\ntotal: 300\nfracția pierdută: 0.3333\n', '200')
run(code=1); run(0, code=1)
ok('regula 50%')
