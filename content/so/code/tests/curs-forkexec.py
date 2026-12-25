from harness import *
for _ in range(20):
    o = run()[0]; check(o == ''.join(f + '\n' for f in sorted(os.listdir('.'))) + 'Child Complete\n', 'ordine', o)
ok('ls, apoi Child Complete')
