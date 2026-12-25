from harness import *
for _ in range(200): check(run()[0] == 'S1\nS2\n', 'S1 înainte de S2')
ok('200 de rulări')
