from harness import *
from so import *
for n, p, w in ((64, 4, 1024), (64, 2048, 1024), (1024, 4, 4096), (1024, 4, 4097)):
    o, _ = run(n, p, w); check(o == f'TLB reach: {n * p} KB\nintrări necesare: {ceil(w / p)}, working set-ul {"încape" if ceil(w / p) <= n else "nu încape"} în TLB\n', f'{n} {p} {w}', o)
ok('TLB reach')
for bad in ([], [0, 4, 1], [64, 'x', 1]): run(*bad, code=1)
ok('erori')
