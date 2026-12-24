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
same('care\nantet\n', '0 1 2 3 4 5  1 1 2 3 4 5  2 1 2 3 4 5  3 2 2 3 4 5  4 3 3 3 3 4  distanta: 4 stergem c pastram a modificam r in n inseram t pastram e inseram t', 'slide 30')

random.seed(1)
for i in range(180):
    a, b = (rnd(4), rnd(4)) if i < 90 else (''.join(random.choices('abc', k=random.randint(0, 9))), ''.join(random.choices('abc', k=random.randint(0, 9))))
    o = run(f'{a}\n{b}\n').split('\n'); D = edit(a, b); M = [list(map(int, l.split())) for l in o[:len(a) + 1]]; d = int(o[len(a) + 1].split()[1])
    check(M == D and d == D[-1][-1], 'matrice', f'{a} {b}')
    if i < 90: check(d == bfs_dist(a, b), 'distanță', f'{a} {b}')
    res, k, cost = '', 0, 0   # aplicăm operațiile
    for l in o[len(a) + 2:]:
        w = l.split()
        if not w: continue
        if w[0] != 'inseram': check(a[k] == w[1], 'litera din s1', f'{a} {b}'); k += 1
        if w[0] in ('pastram', 'inseram'): res += w[1]
        if w[0] == 'modificam': res += w[3]
        cost += w[0] != 'pastram'
    check(res == b and k == len(a) and cost == d, 'operații', f'{a} {b}')
print('ok aleator')
