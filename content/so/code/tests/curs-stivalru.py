from harness import *
from so import *
o, _ = run(5, *'4 7 0 7 1 0 1 2 1 2 7'.split()); l = o.splitlines()
check(l[9] == '2: 2 1 0 7 4' and l[10] == '7: 7 2 1 0 4', 'figura', o); ok('figura din curs')
random.seed(6)
for _ in range(300):
    s = [random.randint(0, 7) for _ in range(random.randint(1, 25))]; n = random.randint(1, 6); o, _ = run(n, *s); st = []; h = lru(s, n)
    for x, (p, fr, f) in zip(o.splitlines(), h):
        st = ([p] + [q for q in st if q != p])[:n]; check(x == f'{p}: ' + ' '.join(map(str, st)) + (' PF' if f else '') and set(st) == set(fr) - {None}, f'{n} {s}', o)
    check(o.endswith(f'page faults: {faults(h)}\n'), 'total', o)
ok('300 de șiruri aleatoare')
for bad in ([], [3], [0, 1]): run(*bad, code=1)
ok('erori')
