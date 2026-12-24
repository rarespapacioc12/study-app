from harness import *
from af import *

def ask(tip, n, a, b):
    f = lambda E: ''.join(f'{x} {y}\n' for x, y in E)
    return run(f'{tip} {n} {len(a)} {len(b)}\n' + f(a) + f(b)).split()
def ok(tip, n, a, b, want, what=''):
    r = ask(tip, n, a, b); info = f'{what} {tip} {n} {a} {b} {r}'; k = (lambda x, y: (x, y)) if tip == 'orientat' else (lambda x, y: (min(x, y), max(x, y)))
    check(r[0] == ('DA' if want else 'NU'), 'răspuns', info)
    if want:
        f = [0, *map(int, r[1:])]
        check(sorted(f[1:]) == [*range(1, n + 1)] and sorted(k(f[x], f[y]) for x, y in a) == sorted(k(x, y) for x, y in b), 'bijecție', info)
P = lambda s: [tuple(map(int, e.split('-'))) for e in s.split()]
ok('neorientat', 4, P('1-2 2-3 3-4 4-1 2-4'), P('1-2 1-3 1-4 2-3 3-4'), True, 'slide 55')
ok('neorientat', 6, P('1-2 2-3 3-4 4-5 2-6'), P('1-2 2-3 3-4 4-5 4-6'), True, 'slide 53')
ok('neorientat', 6, P('1-2 2-3 3-4 4-5 2-6'), P('1-2 2-3 3-4 4-5 3-6'), False, 'slide 59')
C = '1-2 2-3 3-4 4-5 5-6 6-7 7-8 8-1 '
g8 = [P(C + '1-5 2-6 3-7 4-8'), P(C + '1-6 2-5 3-8 4-7'), P(C + '1-3 2-8 4-6 5-7')]
for i in range(3):
    for j in range(3): ok('neorientat', 8, g8[i], g8[j], i == j, 'slide 61')
ok('orientat', 9, P('5-4 4-3 3-2 2-1 2-6 8-2 3-7 9-3'), P('1-2 2-3 3-4 4-5 2-6 8-2 3-7 9-3'), False, 'slide 62')
print('ok curs')

random.seed(1)
for _ in range(200):
    n = random.randint(1, 5); d = random.random() < .5; tip = 'orientat' if d else 'neorientat'
    a = rand_graph(n, random.randint(0, 8), directed=d); q = random.sample(range(1, n + 1), n)
    b = [(q[x - 1], q[y - 1]) for x, y in a] if random.random() < .5 else rand_graph(n, len(a), directed=d)
    s = lambda E: G(' '.join([*map(str, range(1, n + 1)), *(f'{x}{">" if d else "-"}{y}' for x, y in E)]), d)
    ok(tip, n, a, b, isomorphic(s(a), s(b)))
print('ok aleator')
