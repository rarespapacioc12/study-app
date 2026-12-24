from harness import *
from af import *

same('6 6\n1 2 3\n1 4 1\n2 4 2\n3 4 3\n1 5 100\n2 5 100\n3 5 100\n', '6 2 4 1 2 4 2 2 4 3')

random.seed(1)
for it in range(200):
    n = random.randint(3, 7)
    es = rand_graph(n, random.randint(0, 12), weights=(1, 9 if it % 4 else 10**9), connected=True)
    abc = random.sample(range(1, n + 1), 3)
    text = f'{n} {len(es)}\n{" ".join(map(str, abc))}\n' + ''.join('%d %d %d\n' % e for e in es)
    s = G(' '.join('%d-%d:%d' % e for e in es), False); d = floyd(s)
    lines = [list(map(int, l.split())) for l in run(text).strip().split('\n')]
    best = min(sum(d[a, x] for a in abc) for x in s.V)
    check(lines[0] == [best] and len(lines) == 4, 'costul minim', text)
    ps = [l[1:] for l in lines[1:]]
    check(all(l[0] == len(l) - 1 for l in lines[1:]), 'numărul de vârfuri', text)
    check(len({p[0] for p in ps}) == 1 and [p[-1] for p in ps] == abc, 'capetele', text)
    check(all(e in s.w for p in ps for e in zip(p, p[1:])) and sum(cost(s, p) for p in ps) == best, 'drumurile', text)
print('ok aleator')
