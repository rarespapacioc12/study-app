from harness import *
from so import *
for k in (0, 1, 10, 256):
    o, _ = run(k)
    a, b, z = map(int, re.findall(r': (\d+)', o))
    check(k <= a <= k + 2, f'{k} pagini atinse', o); check(b <= 1 and z == 0, 'a doua trecere și conținutul nul', o)
ok('un page fault pe pagină atinsă, zero-fill')
for bad in ([], [300], ['x'], [-1]): run(*bad, code=1)
ok('argumente greșite')
