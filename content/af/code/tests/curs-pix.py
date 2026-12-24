from harness import *
from af import *

def ask(n, es): return f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
P = lambda s: [tuple(map(int, e.split('-'))) for e in s.split()]
D3 = '2-3 3-4 1-2 4-5 2-5 1-4 1-5'
same(ask(6, P(D3 + ' 2-4 1-6 5-6')), 'impare 0 ridicari 0 inchis DA', 'desenul 1')
same(ask(5, P(D3 + ' 2-4')), 'impare 2 ridicari 0 inchis NU', 'desenul 2')
same(ask(5, P(D3)), 'impare 4 ridicari 1 inchis NU', 'desenul 3')
same(ask(4, P('1-3 1-3 3-4 1-4 1-2 1-2 2-4')), 'impare 4 ridicari 1 inchis NU', 'Königsberg')
rooms = '1-2 1-3 1-4 2-4 2-5 3-4 4-5 1-6 1-6 2-6 2-6 3-6 3-6 4-6 5-6 5-6'
same(ask(6, P(rooms)), 'impare 4 ridicari 1 inchis NU', 'cele 16 segmente')

random.seed(1)
for _ in range(200):
    n = random.randint(1, 5); es = [e for e in ((random.randint(1, n), random.randint(1, n)) for _ in range(random.randint(0, 6))) if e[0] != e[1]]
    # forță brută: 0-1 BFS pe (muchii desenate, poziția pixului), cu cost 1 la ridicare
    full = 2 ** len(es) - 1; best = {}; q = deque(((0, v), 0) for v in range(1, n + 1))
    while q:
        (m, v), c = q.popleft()
        if (m, v) in best: continue
        best[m, v] = c
        for i, (x, y) in enumerate(es):
            if not m >> i & 1 and v in (x, y): q.appendleft(((m | 1 << i, x + y - v), c))
        for u in range(1, n + 1): q.append(((m, u), c + 1))
    lifts = min(c for (m, _), c in best.items() if m == full)
    closed = euler(G(' '.join([*map(str, range(1, n + 1)), *(f'{x}-{y}' for x, y in es)]))) == 'ciclu'
    o = run(ask(n, es)).split()
    check(o[3] == str(lifts) and o[5] == ('DA' if closed else 'NU'), f'așteptat {lifts} {closed}, obținut {o}', ask(n, es))
print('ok aleator')
