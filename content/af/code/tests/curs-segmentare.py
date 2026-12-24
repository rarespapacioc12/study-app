from harness import *
from af import *

same('4 4\n9 5 8 1\n1 6 2 9\n1 2 5\n1 3 5\n2 4 1\n3 4 1\n', '29 FFFB', 'imagine 2 x 2')
same('4 4\n9 5 8 1\n1 6 2 9\n1 2 0\n1 3 0\n2 4 0\n3 4 0\n', '32 FBFB', 'fără penalizări')
random.seed(1)
for _ in range(200):
    L, C = random.choice([(1, 1), (1, 4), (2, 2), (2, 3), (3, 3), (2, 4)]); n = L * C
    ed = [(i * C + j + 1, i * C + j + 2) for i in range(L) for j in range(C - 1)] + [(i * C + j + 1, i * C + j + 1 + C) for i in range(L - 1) for j in range(C)]
    f, b, p = [random.randint(0, 9) for _ in range(n)], [random.randint(0, 9) for _ in range(n)], [random.randint(0, 6) for _ in ed]
    q = lambda F: sum(f[i] if F[i] else b[i] for i in range(n)) - sum(w for (i, j), w in zip(ed, p) if F[i - 1] != F[j - 1])
    text = f'{n} {len(ed)}\n' + ' '.join(map(str, f)) + '\n' + ' '.join(map(str, b)) + '\n' + ''.join('%d %d %d\n' % (*e, w) for e, w in zip(ed, p))
    o = run(text).split()
    check(int(o[0]) == max(map(q, product((0, 1), repeat=n))) == q([x == 'F' for x in o[1]]), 'segmentare', text)
print('ok aleator')
