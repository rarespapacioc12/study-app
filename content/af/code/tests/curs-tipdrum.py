from harness import *
from af import *

A = '6 10 5\n1 2\n1 3\n3 1\n1 5\n2 3\n2 4\n4 6\n6 2\n5 6\n6 5\n'
same(A + '6 1 2 4 6 2 4\n6 1 2 4 6 2 3\n4 1 2 4 6\n3 1 4 6\n1 3\n', 'drum 5\nsimplu 5\nelementar 3\nnu este drum\nelementar 0')

random.seed(1)
for _ in range(120):
    n = random.randint(2, 5); es = rand_graph(n, random.randint(2, 14), directed=True); qs = []
    for _ in range(8):
        p = [random.randint(1, n)]
        while random.random() < .75:
            nx = [y for x, y in es if x == p[-1]] if random.random() < .95 else [*range(1, n + 1)]
            if not nx: break
            p.append(random.choice(nx))
        qs.append(p)
    text = f'{n} {len(es)} {len(qs)}\n' + ''.join(f'{x} {y}\n' for x, y in es) + ''.join(f'{len(p)} {" ".join(map(str, p))}\n' for p in qs)
    def kind(p):
        a = [(p[i], p[i + 1]) for i in range(len(p) - 1)]
        if any(e not in es for e in a): return 'nu este drum'
        rep = lambda l: any(l[i] == l[j] for i in range(len(l)) for j in range(i))
        return ('drum' if rep(a) else 'simplu' if rep(p) else 'elementar') + f' {len(a)}'
    check(run(text).split('\n')[:-1] == [kind(p) for p in qs], 'tipuri', text)
print('ok aleator')
