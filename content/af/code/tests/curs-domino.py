from harness import *
from af import *

def exista(n):
    P = tuple((i, j) for i in range(n + 1) for j in range(i, n + 1))
    def go(v, rest, s):
        if not rest: return v == s
        return any(go(e[0] + e[1] - v, rest[:i] + rest[i + 1:], s) for i, e in enumerate(rest) if v in e)
    return any(go(s, P, s) for s in range(n + 1))

for n in (*range(0, 21), 50):
    r = run(f'{n}\n').split()
    if n <= 3: check((r != ['NU']) == exista(n), f'forță brută, n = {n}')
    check((r == ['NU']) == (n % 2 == 1), f'paritate, n = {n}')
    if n % 2: continue
    P = [tuple(map(int, x.split('|'))) for x in r]
    check(sorted(tuple(sorted(x)) for x in P) == [(i, j) for i in range(n + 1) for j in range(i, n + 1)], f'toate piesele, n = {n}')
    check(all(a[1] == b[0] for a, b in zip(P, P[1:] + P[:1])), f'regula, n = {n}')
same('2\n', '0|2 2|2 2|1 1|1 1|0 0|0')
print('ok n de la 0 la 20 și 50 (intrarea este un singur număr)')
