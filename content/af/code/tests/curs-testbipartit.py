from harness import *
from af import *

E8 = '1 2\n1 3\n1 4\n1 5\n2 6\n2 11\n3 6\n3 7\n4 7\n4 8\n5 8\n5 11\n6 9\n7 9\n7 10\n8 10\n9 11\n10 11\n'
same('11 18\n' + E8, 'DA V1: 1 6 7 8 11 V2: 2 3 4 5 9 10', 'slide 8')
same('11 19\n' + E8 + '1 7\n', 'NU 3 7 ciclu 3 1 7 3', 'slide 25')
same('11 10\n1 2\n1 3\n1 4\n1 5\n3 6\n4 7\n4 8\n7 9\n7 10\n9 11\n', 'DA V1: 1 6 7 8 11 V2: 2 3 4 5 9 10', 'arborele')

random.seed(1)
for _ in range(200):
    n = random.randint(1, 7); es = rand_graph(n, random.randint(0, 9)); text = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    l = run(text).strip().split('\n'); want = bipartite(G(' '.join([*map(str, range(1, n + 1)), *(f'{x}-{y}' for x, y in es)])))
    check(l[0][:2] == ('DA' if want else 'NU'), 'răspuns', text)
    if want:
        A, B = [{int(x) for x in r.split()[1:]} for r in l[1:]]
        check(A | B == {*range(1, n + 1)} and not A & B and all((x in A) != (y in A) for x, y in es), 'bipartiție', text)
    else:
        c = [int(x) for x in l[1].split()[1:]]
        check(c[0] == c[-1] and len(c) % 2 == 0 and len(set(c)) == len(c) - 1 and all((x, y) in es or (y, x) in es for x, y in zip(c, c[1:])), 'ciclu elementar impar', text)
print('ok aleator')
