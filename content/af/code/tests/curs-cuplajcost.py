from harness import *
from af import *

same('3 2 4\n1 1 4\n2 1 1\n2 2 5\n3 2 2\n', '2 3 2 1 3 2', 'cuplaj 3 cu 2')
same('2 2 4\n1 1 1\n1 2 3\n2 1 2\n2 2 8\n', '2 5 1 2 2 1', 'doi lucrători')
random.seed(1)
for _ in range(200):
    p, q = random.randint(1, 4), random.randint(1, 4); e = [(i, j, random.randint(0, 9)) for i in range(1, p + 1) for j in range(1, q + 1) if random.random() < .5][:9]
    text = f'{p} {q} {len(e)}\n' + ''.join('%d %d %d\n' % x for x in e)
    bun = lambda M: len({x[0] for x in M}) == len({x[1] for x in M}) == len(M)
    k, c = min((-len(M), sum(x[2] for x in M)) for r in range(len(e) + 1) for M in combinations(e, r) if bun(M))
    o = list(map(int, run(text).split())); M = [x for x in e if (x[0], x[1]) in set(zip(o[2::2], o[3::2]))]
    check(o[:2] == [-k, c] and bun(M) and len(M) == -k and sum(x[2] for x in M) == c, 'cuplaj', text)
print('ok aleator')
