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
same('care\nantet\n', 4)

random.seed(1)
for i in range(180):
    a, b = (rnd(4), rnd(4)) if i < 90 else (rnd(12), rnd(12))
    check(run(f'{a}\n{b}\n').strip() == str(bfs_dist(a, b) if i < 90 else edit(a, b)[-1][-1]), 'distanță', f'{a} {b}')
print('ok aleator')
