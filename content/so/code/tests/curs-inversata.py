from harness import *
from so import *
T = '1024 6\n1 0 2 0 1 2 -1 -1 2 1 1 1\n'
o, _ = run(inp=T + '1 2100 2 1100 1 1100 2 2100')
check(o == '(1, 2, 52) -> i = 2, 3 comparări, adresa 2100\n(2, 1, 76) -> i = 4, 5 comparări, adresa 4172\n(1, 1, 76) -> i = 5, 6 comparări, adresa 5196\n(2, 2, 52) -> trap după 6 comparări\n', 'exemplu', o)
o, _ = run(inp='4096 3\n1 5 2 8 1 6\n1 20480 2 20480')
check(o == '(1, 5, 0) -> i = 0, 1 comparări, adresa 0\n(2, 5, 0) -> trap după 3 comparări\n', 'partajare', o)
run(inp='1024 2 1 0', code=1)
ok('tabelă inversată')
