from harness import *
from af import *

def cauta(es, inchis):
    def go(v, rest, s):
        if not rest: return v == s or not inchis
        return any(go(e[1], rest[:i] + rest[i + 1:], s) for i, e in enumerate(rest) if e[0] == v)
    return any(go(s, tuple(es), s) for s in {e[0] for e in es})

def verifica(n, es):
    text = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    r = run(text).split(); tip = 'CIRCUIT' if cauta(es, True) else 'DRUM' if cauta(es, False) else 'NU'
    check(r[0] == tip, f'trebuia {tip}', text)
    if tip != 'NU':
        c = list(map(int, r[1:])); check(Counter(zip(c, c[1:])) == Counter(es) and (c[0] == c[-1]) == (tip == 'CIRCUIT'), 'traseu', text)
    return r

print('B2:', verifica(4, [(1, 1), (1, 2), (2, 3), (2, 4), (3, 1), (3, 2), (4, 3), (4, 4)]))   # 00, 01, 10, 11
print('drum:', verifica(4, [(1, 2), (2, 3), (3, 1), (1, 4)]))
random.seed(1); tipuri = Counter()
for k in range(400):
    n = random.randint(1, 5); c = [random.randint(1, n) for _ in range(random.randint(2, 8))]
    es = [(random.randint(1, n), random.randint(1, n)) for _ in range(random.randint(1, 6))] if k % 3 == 0 else list(zip(c, c[1:] + (c[:1] if k % 3 == 1 else [])))
    random.shuffle(es); tipuri[verifica(n, es)[0]] += 1
check(min(tipuri.values()) > 30 and len(tipuri) == 3, 'cazuri variate')
print('ok aleator')
