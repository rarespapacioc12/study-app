from harness import *
for _ in range(100): check(run()[0] == 'First!\nLast!\n', 'ordine')
ok('ordinea First, Last în 100 de rulări')
