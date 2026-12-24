from harness import *
from af import *

same('5 6 2\n1 2\n2 3\n2 4\n3 4\n1 4\n3 5\n1 5', 3)

random.seed(1)
for _ in range(200):
    n = random.randint(2, 9); es = rand_graph(n, random.randint(n - 1, n + 4), connected=True); S = random.sample(range(1, n + 1), random.randint(2, min(n, 4)))
    text = f'{n} {len(es)} {len(S)}\n' + ''.join(f'{x} {y}\n' for x, y in es) + ' '.join(map(str, S)) + '\n'
    d = floyd(' '.join(f'{x}-{y}' for x, y in es))
    check(int(run(text)) == min(d[a, b] for a in S for b in S if a != b), 'distanța minimă', text)
print('ok aleator')
