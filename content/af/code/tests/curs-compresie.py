from harness import *
from af import *

same('10\n0 3 1 1 3 0 1 7 2 2\n9\n', '1 0 1 1 1 3 0 1 7 1 2')

random.seed(1)
for _ in range(150):
    n = random.randint(1, 10); perm = random.sample(range(1, n + 1), n); tata = [0] * (n + 1)
    for i in range(1, n): tata[perm[i]] = random.choice([0] + perm[:i] * 2)
    u = random.randint(1, n); drum = [u]
    while tata[drum[-1]]: drum.append(tata[drum[-1]])
    exp = [drum[-1] if i in drum[:-1] else tata[i] for i in range(1, n + 1)]
    t = f'{n}\n{" ".join(map(str, tata[1:]))}\n{u}\n'; check(list(map(int, run(t).split())) == [drum[-1]] + exp, 'compresie', t)
print('ok aleator')
