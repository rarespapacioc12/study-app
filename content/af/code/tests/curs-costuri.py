from harness import *
from af import *

def bfs_dist(a, b, costs=(1, 1, 1)):
    """Costul minim, căutat direct în graful cuvintelor (Dijkstra pe șiruri), fără programare dinamică pe prefixe."""
    I, D, M = costs; d = {a: 0}; h = [(0, a)]; alf = sorted(set(a + b)); L = len(a) + len(b)
    while h:
        k, s = heappop(h)
        if s == b: return k
        if d[s] < k: continue
        nxt = [(s[:i] + s[i + 1:], D) for i in range(len(s))] + [(s[:i] + c + s[i + 1:], M) for i in range(len(s)) for c in alf if c != s[i]]
        if len(s) < L: nxt += [(s[:i] + c + s[i:], I) for i in range(len(s) + 1) for c in alf]
        for t, c in nxt:
            if k + c < d.get(t, inf): d[t] = k + c; heappush(h, (k + c, t))
def rnd(k): return ''.join(random.choices('ab', k=random.randint(0, k)))
same('1 1 1\ncare\nantet\n', 4)
same('1 1 2\ncare\nantet\n', 5, 'fără modificare')

random.seed(1)
for _ in range(120):
    a, b = rnd(3), rnd(3); c = tuple(random.randint(1, 4) for _ in range(3))
    check(run(f'{c[0]} {c[1]} {c[2]}\n{a}\n{b}\n').strip() == str(bfs_dist(a, b, c)), 'cost', f'{c} {a} {b}')
print('ok aleator')
