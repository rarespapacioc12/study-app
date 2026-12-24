from harness import *
from af import *

def exista(es):
    """Forță brută: caută un traseu închis care folosește fiecare muchie o dată."""
    s = es[0][0]
    def go(v, rest):
        if not rest: return v == s
        return any(go(e[0] + e[1] - v, rest[:i] + rest[i + 1:]) for i, e in enumerate(rest) if v in e)
    return go(s, tuple(es))

def verifica(n, es, ok=None):
    text = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    r = run(text).split(); ok = exista(es) if ok is None else ok
    check((r != ['NU']) == ok, 'răspuns', text)
    if ok:
        c = list(map(int, r))
        check(c[0] == c[-1] and Counter(tuple(sorted(e)) for e in zip(c, c[1:])) == Counter(tuple(sorted(e)) for e in es), 'ciclu', text)
    return r

# graful din slide-ul 37
g9 = [(1, 2), (1, 5), (2, 3), (2, 4), (2, 6), (3, 4), (3, 8), (3, 9), (4, 5), (4, 7), (5, 6), (5, 7), (8, 9)]
print('slide 37:', ' '.join(verifica(9, g9, True)))
check(verifica(4, [(1, 2), (1, 2), (1, 3), (1, 3), (1, 4), (2, 4), (3, 4)]) == ['NU'], 'Königsberg')
check(verifica(6, [(1, 2), (2, 3), (3, 1), (4, 5), (5, 6), (6, 4)]) == ['NU'], 'două componente')
verifica(1, [(1, 1)])
random.seed(1); da = 0
for k in range(300):
    n = random.randint(1, 5)
    if k % 2: es = [(random.randint(1, n), random.randint(1, n)) for _ in range(random.randint(1, 7))]
    else:                                    # traseu închis aleator, deci sigur eulerian
        c = [random.randint(1, n) for _ in range(random.randint(1, 8))]; es = list(zip(c, c[1:] + c[:1])); random.shuffle(es)
    da += verifica(n, es) != ['NU']
check(da >= 150, 'cazuri variate')
# lanț lung: fără recursie, deci fără depășirea stivei
N = 200000; r = run(f'{N} {N}\n' + ''.join(f'{i} {i % N + 1}\n' for i in range(1, N + 1))).split()
check(len(r) == N + 1, 'ciclu lung')
print('ok aleator')
