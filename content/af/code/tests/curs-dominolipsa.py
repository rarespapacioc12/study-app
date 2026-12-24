from harness import *
from af import *

def cover(m, n, gone):
    free = frozenset((i, j) for i in range(m) for j in range(n)) - set(gone)
    def go(f):
        if not f: return True
        i, j = min(f)
        return any(c in f and go(f - {(i, j), c}) for c in ((i, j + 1), (i + 1, j)))
    return go(free)
same('4 4 1 2 2 4\n', 'DA', 'tabla din curs')
same('4 4 1 1 4 4\n', 'NU', 'colțuri opuse')
for m in range(1, 6):
    for n in range(1, 9 if m == 1 else 5):
        check(m == n == 1 or cover(m, n, []) == (m * n % 2 == 0), f'tabla întreagă {m}x{n}')
        for a, b in combinations([(i, j) for i in range(m) for j in range(n)], 2):
            text = f'{m} {n} {a[0]+1} {a[1]+1} {b[0]+1} {b[1]+1}\n'
            check(run(text).strip() == ('DA' if cover(m, n, [a, b]) else 'NU'), 'criteriul', text)
print('ok aleator')
