from harness import *
from af import *

same('4 5\n1 2 2\n2 4 3\n1 4 4\n1 3 5\n3 4 9\n', '10 4\n3 1 2 4', 'exemplu propriu')

random.seed(1)
for _ in range(200):
    n = random.randint(1, 6)
    es = rand_graph(n, random.randint(0, 10), weights=(0, 7), connected=random.random() < .7)
    text = f'{n} {len(es)}\n' + ''.join(f'{x} {y} {c}\n' for x, y, c in es)
    H = g(G(' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}-{y}:{c}' for x, y, c in es)))
    d = dist(H, n)
    def best(u): return max([H.w[u, v] + best(v) for v in H.adj[u] if d[v] < d[u]], default=0)   # toate drumurile
    out = run(text).split(); total, k, path = int(out[0]), int(out[1]), [int(x) for x in out[2:]]
    check(total == max(best(u) for u in H.V), 'greutate maximă', text)
    check(k == len(path) and all((x, y) in H.w and d[x] > d[y] for x, y in zip(path, path[1:])) and cost(H, path) == total, 'drum valid', text)
print('ok aleator')
