from harness import *
from so import *
def model(cap, ops):
    s, out = [], []
    for op in ops:
        if op[0] == '+':
            for _ in range(int(op[1:])):
                k = next((i for i, x in enumerate(s) if 0 < x < cap), None)
                if k is None: k = next((i for i, x in enumerate(s) if x == 0), None)
                if k is None: s.append(0); k = len(s) - 1
                s[k] += 1
        else: s[int(op[1:]) - 1] -= 1
        out.append(f'{op}: ' + ', '.join(f'{x}/{cap} ' + ('plin' if x == cap else 'parțial' if x else 'gol') for x in s))
    return out
e = '+7 +2 -1 +1 +1 -2 -2 -2 +1'.split(); o, _ = run(12288, 1740, *e); check(o.splitlines() == ['obiecte pe slab: 7, octeți nefolosiți: 108'] + model(7, e), 'enunț', o); print(o); ok('exemplul'); random.seed(16)
for _ in range(100):
    cap = random.randint(1, 6); ops, s = [], []
    for _ in range(12):
        ops.append(f'+{random.randint(1, 5)}'); st = [int(x.split('/')[0]) for x in model(cap, ops)[-1].split(': ')[1].split(', ')]
        if random.random() < .7: ops.append(f'-{random.choice([i for i, x in enumerate(st) if x]) + 1}')
    o, _ = run(cap * 10 + 3, 10, *ops); check(o.splitlines()[1:] == model(cap, ops), str(ops), o)
ok('100 de secvențe')
for bad in ([], [10, 20], [10, 5, '-1'], [10, 5, 'x']): run(*bad, code=1)
ok('erori')
