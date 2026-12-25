from harness import *
from so import *
def model(na, nb, s):
    k = [ord(x[0]) * 1000 + int(x[1:]) for x in s]; A = [x for x in k if x < 66000]; B = [x for x in k if x >= 66000]
    g = lru(k, na + nb); ga = sum(f for p, _, f in g if p < 66000)
    la, lb = (faults(lru(A, na)) if A else 0), (faults(lru(B, nb)) if B else 0)
    return f'local:  A {la}, B {lb}, total {la + lb}\nglobal: A {ga}, B {faults(g) - ga}, total {faults(g)}\n'
random.seed(11)
for t in range(200):
    s = [random.choice('AB') + str(random.randint(0, 5)) for _ in range(random.randint(1, 30))]; a, b = random.randint(1, 4), random.randint(1, 4)
    if t == 0: s, a, b = 'A1 B1 A2 B1 A3 B1 A1 B1 A2 B1 A3 B1'.split(), 2, 2
    if t == 1: s, a, b = 'A1 B1 A2 B2 B3 B4 A1 B1 A2 B2 B3 B4'.split(), 2, 2
    o, _ = run(a, b, *s); check(o == model(a, b, s), str(s), o)
    if t < 2: print(o)
ok('200 de cazuri')
for bad in ([], [2, 2], [2, 2, 'C1'], [2, 0, 'A1']): run(*bad, code=1)
ok('erori')
