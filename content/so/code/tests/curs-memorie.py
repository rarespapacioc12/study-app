from harness import *
for _ in range(20):
    o = run()[0]; a = [int(l.split()[-1], 16) for l in o.splitlines()]
    check(len(a) == 6 and a == sorted(a) and len(set(a)) == 6, 'ordinea zonelor', o)
ok('text < data < bss < heap < stack < argumente')
