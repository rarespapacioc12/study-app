from harness import *
from af import *

same('3 3\n1 2\n2 3\n3 1\n', 0)
same('1 0\n', 1, 'fără muchii')

random.seed(1)
for _ in range(250):
    n = random.randint(1, 8); es = rand_graph(n, random.randint(0, 14), connected=True)
    text = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es); out = [int(x) for x in run(text).split()]
    check(out[0] == (len(es) % 2 == 0), 'paritate', text)
    if out[0]:
        t = [out[i:i + 3] for i in range(1, len(out), 3)]
        used = sorted(tuple(sorted(e)) for x, y, z in t for e in ((x, y), (y, z)))
        check(used == sorted(tuple(sorted(e)) for e in es) and all(x != z for x, _, z in t), 'fiecare muchie o dată', text)
    else: check(len(out) == 1, 'doar 0', text)
print('ok aleator')
