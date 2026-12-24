from harness import *
from af import *

def ok(I, want=None):
    text = f'{len(I)}\n' + ''.join(f'{a} {b}\n' for a, b in I); o = [*map(int, run(text).split())]; k, s = o[0], o[1:]
    es = [(i, j) for i in range(len(I)) for j in range(i) if max(I[i][0], I[j][0]) < min(I[i][1], I[j][1])]
    best = chromatic(G(' '.join([*map(str, range(len(I))), *(f'{i}-{j}' for i, j in es)])))
    check(k == best == len(set(s)) and (want is None or k == want) and len(s) == len(I) and all(s[i] != s[j] for i, j in es), f'săli {best}', text + str(o))
    return o
o = ok([(1, 4), (2, 3), (2, 5), (6, 8), (3, 8), (6, 7)], 3); check(o == [3, 1, 2, 3, 3, 2, 1], 'repartizarea din curs', str(o)); print('ok curs')
random.seed(1)
for _ in range(150):
    ok([(a, a + random.randint(1, 5)) for a in (random.randint(0, 9) for _ in range(random.randint(1, 7)))])
print('ok aleator')
