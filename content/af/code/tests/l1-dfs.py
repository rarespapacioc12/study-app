from harness import *
from af import *

same('6 3\n1 2\n1 4\n3 5', 3)

random.seed(1)
for _ in range(150):
    n = random.randint(1, 8); es = rand_graph(n, random.randint(0, 9))
    text = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    c = {v: v for v in range(1, n + 1)}   # etichete unite pe fiecare muchie
    for x, y in es: a, b = c[x], c[y]; c = {v: a if k == b else k for v, k in c.items()}
    check(int(run(text)) == len(set(c.values())), 'componente', text)
print('ok aleator')
