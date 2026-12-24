from harness import *
from af import *

def acoperibila(P):
    """Forță brută: primul pătrățel liber se acoperă la dreapta sau în jos."""
    if not P: return True
    l, c = min(P)
    return any(b in P and acoperibila(P - {(l, c), b}) for b in ((l, c + 1), (l + 1, c)))

def verifica(m, n, lipsa):
    text = f'{m} {n} {len(lipsa)}\n' + ''.join(f'{l} {c}\n' for l, c in lipsa)
    P = frozenset(product(range(1, m + 1), range(1, n + 1))) - set(lipsa)
    r = run(text).split(); ok = acoperibila(P)
    check((r[0] == 'DA') == ok, 'răspuns', text)
    if ok:
        v = list(map(int, r[1:])); piese = [((v[i], v[i + 1]), (v[i + 2], v[i + 3])) for i in range(0, len(v), 4)]
        check(sorted(x for p in piese for x in p) == sorted(P), 'fiecare pătrățel o dată', text)
        check(all(abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 for a, b in piese), 'piese', text)
    return ok

check(verifica(4, 4, []), '4x4')
check(verifica(4, 4, [(1, 2), (2, 4)]), 'slide 13')
check(verifica(4, 4, [(1, 2), (2, 3)]) is False, 'aceeași culoare')
# table m x n cu m * n par, m, n >= 2: rămâne acoperibilă exact când culorile diferă
for m, n in ((2, 2), (2, 3), (3, 4), (4, 4)):
    for a, b in combinations(list(product(range(1, m + 1), range(1, n + 1))), 2):
        check(verifica(m, n, [a, b]) == ((sum(a) + sum(b)) % 2 == 1), 'Gomory')
check(verifica(1, 4, [(1, 2), (1, 3)]) is False, 'o singură linie')
random.seed(1)
for _ in range(150):
    m, n = random.randint(1, 5), random.randint(1, 5); T = list(product(range(1, m + 1), range(1, n + 1)))
    verifica(m, n, random.sample(T, random.randint(0, min(6, len(T)))))
print('ok aleator')
