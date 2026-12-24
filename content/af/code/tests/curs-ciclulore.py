from harness import *
from af import *

def text(es, n): return f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
def is_cycle(es, n, c): s = {frozenset(e) for e in es}; return len(c) == n + 1 and c[0] == c[-1] and set(c) == set(range(1, n + 1)) and all(frozenset(e) in s for e in zip(c, c[1:]))
EX = [(1, 2), (1, 3), (1, 4), (2, 3), (2, 5), (3, 4), (4, 5)]
check(is_cycle(EX, 5, list(map(int, run(text(EX, 5)).split()))), 'exemplu'); print('ok exemplu')
same('5 4\n1 2\n2 3\n3 4\n4 5\n', 'conditia nu este indeplinita', 'lanț')

random.seed(1); done = 0
while done < 250:
    n = random.randint(3, 9) if done < 200 else random.randint(20, 40); V = range(1, n + 1)
    # pornim de la un graf și adăugăm muchii până când este îndeplinită condiția lui Ore
    s = {frozenset(e) for e in rand_graph(n, random.randint(0, n * (n - 1) // 2))}
    while True:
        d = Counter(v for e in s for v in e); bad = [p for p in combinations(V, 2) if frozenset(p) not in s and d[p[0]] + d[p[1]] < n]
        if not bad: break
        s.add(frozenset(random.choice(bad)))
    es = [tuple(e) for e in s]; random.shuffle(es); t = text(es, n)
    check(is_cycle(es, n, list(map(int, run(t).split()))), 'ciclu hamiltonian', t); done += 1
for _ in range(100):   # fără condiție: fie un ciclu corect, fie mesajul
    n = random.randint(1, 7); es = rand_graph(n, random.randint(0, 21)); t = text(es, n); out = run(t)
    check(out.startswith('conditia') or is_cycle(es, n, list(map(int, out.split()))), 'mesaj sau ciclu', t)
print('ok aleator')
