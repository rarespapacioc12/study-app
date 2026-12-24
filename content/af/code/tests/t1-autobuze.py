from harness import *
from af import *

same('7\n3 7 14 12 28 5 15\n', '2')
same('3\n6 3 6\n', '1', 'valori egale')
same('2\n1 10000000\n', '1', 'valoare mare')

random.seed(1)
for _ in range(150):
    n = random.randint(1, 12); v = [random.randint(1, random.choice([5, 30, 60])) for _ in range(n)]
    s = ' '.join(map(str, range(n))) + ' ' + ' '.join(f'{i}-{j}' for i in range(n) for j in range(i) if v[i] % v[j] == 0 or v[j] % v[i] == 0)
    t = f'{n}\n{" ".join(map(str, v))}\n'; check(run(t).split() == [str(len(components(G(s, False))))], 'componente', t)
print('ok aleator')
