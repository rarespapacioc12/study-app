from harness import *
from af import *

same('care\nantet\n', 'car-e- -antet ca-re- -antet care- antet alinieri: 3', 'care și antet')

def toate(a, b):
    """Toate alinierile, optime sau nu: (sus, jos)."""
    if not a and not b: yield '', ''
    if b: yield from ((s + '-', j + b[-1]) for s, j in toate(a, b[:-1]))
    if a: yield from ((s + a[-1], j + '-') for s, j in toate(a[:-1], b))
    if a and b: yield from ((s + a[-1], j + b[-1]) for s, j in toate(a[:-1], b[:-1]))

random.seed(1)
for _ in range(120):
    a, b = (''.join(random.choices('abc', k=random.randint(1, 5))) for _ in range(2))
    t = list(toate(a, b)); cost = lambda p: sum(x != y for x, y in zip(*p)); m = min(map(cost, t)); best = sorted(p for p in t if cost(p) == m)
    o = run(f'{a}\n{b}\n').split(); got = sorted(zip(o[:-2:2], o[1:-2:2]))
    check(got == best and int(o[-1]) == len(best), 'alinieri', f'{a} {b}')
print('ok aleator')
