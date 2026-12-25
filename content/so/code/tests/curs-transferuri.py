from harness import *
from so import *
def model(a, n):
    h = lru([int(x[:-1]) for x in a], n); d, prev, w = set(), set(), 0
    for x, (p, fr, f) in zip(a, h):
        cur = set(fr) - {None}; gone = prev - cur; w += len(gone & d); d -= gone; prev = cur
        if x[-1] == 'w': d.add(p)
    return faults(h), w
random.seed(8)
for t in range(300):
    a = [f'{random.randint(0, 6)}{random.choice("rw")}' for _ in range(random.randint(1, 25))] if t else '1r 2w 3r 4r 2r 1w 5r 3r 4w 2r'.split(); n = random.randint(1, 5) if t else 3
    o, _ = run(n, *a); r, w = model(a, n); check(o.endswith(f'citiri: {r}, scrieri: {w}, transferuri: {r + w}\n'), f'{n} {a}', o)
    if not t: print(o)
ok('300 de șiruri')
for bad in ([], [3], [3, '1x'], [3, 'r']): run(*bad, code=1)
ok('erori')
