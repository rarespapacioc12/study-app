from harness import *
from af import *

same('6 5\n11 -5 -12 8 6 3\n1 3\n1 6\n4 6\n6 2\n2 5\n', '12 2 4 5 6', 'cursul 9.3')
random.seed(1)
for _ in range(250):
    n = random.randint(1, 8); p = [random.randint(-9, 9) for _ in range(n)]; dep = rand_graph(n, random.randint(0, 10), directed=True)
    text = f'{n} {len(dep)}\n' + ' '.join(map(str, p)) + '\n' + ''.join('%d %d\n' % e for e in dep)
    o = list(map(int, run(text).split())); real = lambda A: all(j in A for i, j in dep if i in A); prof = lambda A: sum(p[i - 1] for i in A)
    best = max(prof(A) for k in range(n + 1) for A in combinations(range(1, n + 1), k) if real(A))
    check(o[0] == best == prof(o[1:]) and real(o[1:]), 'profit maxim', text)
print('ok aleator')
