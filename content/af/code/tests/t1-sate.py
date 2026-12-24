from harness import *
from af import *

same('11 7 1 11\n1 7 10\n4 6 4\n5 7 4\n6 8 5\n2 10 15\n4 11 13\n5 8 8\n', 18)

random.seed(1)
for _ in range(150):
    n = random.randint(1, 9); pos = sorted(random.sample(range(1000000000), n))
    es = rand_graph(n, random.randint(0, 12), connected=True); x, y = random.randint(1, n), random.randint(1, n)
    text = f'{n} {len(es)} {x} {y}\n' + ''.join(f'{min(e)} {max(e)} {pos[max(e)-1] - pos[min(e)-1]}\n' for e in es)
    check(int(run(text)) == abs(pos[x-1] - pos[y-1]), 'distanța', text)
print('ok aleator')
