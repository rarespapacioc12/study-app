from harness import *
from so import *
for _ in range(20): check(run()[0] == 'comun = 2, privat = 1\n', 'comun și privat')
ok('pagini partajate și private')
