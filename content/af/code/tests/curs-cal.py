from harness import *
from af import *

def table(n):
    """Distanțele calului prin puteri ale relației de mutare (fără coadă)."""
    C = [(x, y) for x in range(n) for y in range(n)]; N = {c: [d for d in C if sorted((abs(c[0]-d[0]), abs(c[1]-d[1]))) == [1, 2]] for c in C}; R = {}
    for c in C:
        S, k = {c}, 0; R[c] = {c: 0}
        while True:
            T = S | {d for x in S for d in N[x]}; k += 1
            if T == S: break
            for d in T - S: R[c][d] = k
            S = T
    return R
T = {n: table(n) for n in range(1, 9)}; name = lambda c: 'abcdefgh'[c[0]] + str(c[1] + 1)
same('8 a1 h8\n', 6, 'colțuri opuse'); same('8 e4 e5\n', 3, 'pătrat vecin'); same('3 a1 b2\n', -1, 'inaccesibil')
check(sorted(name(c) for c, k in T[8][4, 3].items() if k == 1) == ['c3', 'c5', 'd2', 'd6', 'f2', 'f6', 'g3', 'g5'], 'mutările din e4')
random.seed(1)
for _ in range(200):
    n = random.randint(1, 8); a, b = [(random.randrange(n), random.randrange(n)) for _ in '12']
    check(int(run(f'{n} {name(a)} {name(b)}\n')) == T[n][a].get(b, -1), 'mutări', f'{n} {name(a)} {name(b)}')
print('ok aleator')
