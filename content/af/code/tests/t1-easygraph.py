from harness import *
from af import *

same('1\n4 3\n-3 -1 15 5\n1 3\n3 2\n2 4\n', '19')
same('2\n1 0\n-7\n2 1\n-5 -2\n1 2\n', '-7 -2', 'valori negative')
same('1\n3 2\n1000000000 1000000000 1000000000\n1 2\n2 3\n', '3000000000', 'sumă mare')

random.seed(1)
for _ in range(100):
    T, inp, exp = random.randint(1, 4), '', []
    for _ in range(T):
        n = random.randint(1, 6)
        p = random.sample(range(1, n + 1), n)
        es = [(p[x - 1], p[y - 1]) for x, y in rand_graph(n, random.randint(0, 10))]
        val = [random.randint(-9, 9) for _ in range(n)]
        s = ' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}>{y}' for x, y in es)
        g_ = G(s, True)
        exp.append(max(sum(val[v - 1] for v in d) for a in g_.V for b in g_.V for d in simple_paths(g_, a, b)))
        inp += f'{n} {len(es)}\n' + ' '.join(map(str, val)) + '\n' + ''.join(f'{x} {y}\n' for x, y in es)
    check(list(map(int, run(f'{T}\n{inp}').split())) == exp, f'așteptat {exp}', inp)
print('ok aleator')
