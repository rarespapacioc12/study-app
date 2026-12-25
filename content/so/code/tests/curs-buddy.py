from harness import *
from so import *
class B:
    """Model independent: arbore binar de blocuri."""
    def __init__(s, d): s.d, s.n, s.k = d, None, None
    def leaves(s): return [s] if not s.k else s.k[0].leaves() + s.k[1].leaves()
    def merge(s):
        if s.k:
            for x in s.k: x.merge()
            if all(not x.k and x.n is None for x in s.k): s.k = None
def model(t, ops):
    r = B(t); out = []
    for op in ops:
        if op[0] == '-':
            x = [l for l in r.leaves() if l.n == op[1]]; m = '' if x else ' nu există'
            if x: x[0].n = None; r.merge()
        else:
            q = int(op[2:]); f = [l for l in r.leaves() if l.n is None and l.d >= q]
            if not f: m = ' refuzat'
            else:
                l = min(f, key=lambda l: l.d); z = buddy(l.d, q)[-1]
                while l.d > z: l.k = [B(l.d // 2), B(l.d // 2)]; l = l.k[0]
                l.n = op[0]; m = f' {l.d} KB, pierdere internă {l.d - q} KB'
        out.append(f'{op}:{m} |' + ''.join(f' {l.n or "."}{l.d}' for l in r.leaves()))
    return out
o, _ = run(256, 'A=21'); check(o == 'A=21: 32 KB, pierdere internă 11 KB | A32 .32 .64 .128\n', 'curs', o); ok('exemplul din curs')
e = 'A=70 B=35 C=80 D=60 -A -B D=60 -D -C'.split(); o, _ = run(256, *e); check(o.splitlines() == model(256, e), 'enunț', o); print(o); ok('exemplul nou'); random.seed(15)
for _ in range(200):
    t = 2 ** random.randint(0, 10); used, ops = [], []
    for c in 'ABCDEFGHIJKLMNOPQRST':
        if used and random.random() < .5: x = random.choice(used); used.remove(x); ops.append('-' + x)
        ops.append(f'{c}={random.randint(1, max(1, t // 2))}'); used.append(c)
    o, _ = run(t, *ops); check(o.splitlines() == model(t, ops), f'{t} {ops}', o)
ok('200 de secvențe')
for bad in ([], [100, 'A=1'], [256, 'A'], [256, 'A=x']): run(*bad, code=1)
ok('erori')
