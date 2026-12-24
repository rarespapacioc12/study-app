"""Algoritmi de referință pentru verificarea întrebărilor de la AF.

Un graf se scrie ca text: „1-2:5 2>3 4” (muchie, arc, cost după „:”, vârf izolat).
Funcțiile preferă metode directe (forță brută, definiție), ca să confirme independent rezultatele.
La parcurgeri, vecinii se iau în ordine crescătoare.
"""
from itertools import combinations, permutations, product, chain
from collections import deque, Counter, defaultdict
from fractions import Fraction
from heapq import heappush, heappop
from math import inf, factorial, comb
import re

def _v(x): return int(x) if re.fullmatch(r'\d+', x) else x

class G:
    """Graf: V (vârfuri sortate), E (listă (x, y, cost)), directed."""
    def __init__(self, s, directed=None):
        self.E, V = [], set(); self.directed = ('>' in s) if directed is None else directed
        for t in s.split():
            m = re.fullmatch(r"([^\s:>-]+)(?:([->])([^\s:>-]+)(?::(-?[\d./]+))?)?", t)
            if not m: raise ValueError('graf: ' + t)
            a = _v(m[1]); V.add(a)
            if m[2]:
                b = _v(m[3]); V.add(b); c = m[4]
                self.E.append((a, b, 1 if c is None else int(c) if re.fullmatch(r'-?\d+', c) else Fraction(c)))
        self.V = sorted(V, key=lambda x: (isinstance(x, str), x))
        self.adj = {v: [] for v in self.V}; self.w = {}
        for a, b, c in self.E:
            self.adj[a].append(b); self.w[a, b] = min(c, self.w.get((a, b), c))
            if not self.directed:
                if a != b: self.adj[b].append(a)
                self.w[b, a] = min(c, self.w.get((b, a), c))
        for v in self.V: self.adj[v].sort(key=lambda x: (isinstance(x, str), x))
def g(x): return x if isinstance(x, G) else G(x)

def degrees(s):
    """Neorientat: {v: grad}, bucla contează de două ori. Orientat: {v: (grad interior, grad exterior)}."""
    s = g(s)
    if s.directed: return {v: (sum(b == v for _, b, _ in s.E), sum(a == v for a, _, _ in s.E)) for v in s.V}
    return {v: sum((a == v) + (b == v) for a, b, _ in s.E) for v in s.V}
def bfs(s, start):
    """(ordinea vizitării, distanțe, tați)"""
    s = g(s); order, d, p, q = [], {start: 0}, {start: None}, deque([start])
    while q:
        u = q.popleft(); order.append(u)
        for v in s.adj[u]:
            if v not in d: d[v], p[v] = d[u] + 1, u; q.append(v)
    return order, d, p
def dfs(s, starts=None):
    """(ordinea vizitării, intrare, ieșire, tați); timpii pornesc de la 1; implicit din toate vârfurile, crescător."""
    s = g(s); order, tin, tout, p, t = [], {}, {}, {}, [0]
    def go(u, par):
        t[0] += 1; tin[u] = t[0]; p[u] = par; order.append(u)
        for v in s.adj[u]:
            if v not in tin: go(v, u)
        t[0] += 1; tout[u] = t[0]
    for v in (s.V if starts is None else starts if isinstance(starts, (list, tuple)) else [starts]):
        if v not in tin: go(v, None)
    return order, tin, tout, p
def arc_types(s, starts=None):
    """Clasificarea arcelor unui graf orientat simplu: arbore, înapoi, înainte, traversare."""
    s = g(s); _, a, b, p = dfs(s, starts); r = {}
    for u, v, _ in s.E:
        r[u, v] = 'arbore' if p[v] == u else 'înapoi' if a[v] <= a[u] and b[u] <= b[v] else 'înainte' if a[u] < a[v] and b[v] < b[u] else 'traversare'
    return r
def reach(s, u): return set(bfs(s, u)[1])
def components(s):
    """Componente conexe (la grafuri orientate, slab conexe)."""
    s = g(s); left, out = set(s.V), []; und = {v: set() for v in s.V}
    for a, b, _ in s.E: und[a].add(b); und[b].add(a)
    for v in s.V:
        if v in left:
            c, st = {v}, [v]
            while st:
                for y in und[st.pop()] - c: c.add(y); st.append(y)
            left -= c; out.append(sorted(c))
    return out
def scc(s):
    """Componente tare conexe, din definiție."""
    s = g(s); r = {v: reach(s, v) for v in s.V}; out, seen = [], set()
    for v in s.V:
        if v not in seen: c = [u for u in s.V if u in r[v] and v in r[u]]; seen |= set(c); out.append(c)
    return out
def _without(s, e=None, v=None):
    h = G('', s.directed); h.V = [x for x in s.V if x != v]; h.E = [x for i, x in enumerate(s.E) if i != e and v not in x[:2]]; return h
def bridges(s):
    s = g(s); k = len(components(s)); return [s.E[i][:2] for i in range(len(s.E)) if len(components(_without(s, e=i))) > k]
def cut_vertices(s):
    s = g(s); k = len(components(s)); return [v for v in s.V if len(components(_without(s, v=v))) > k]
def is_dag(s): s = g(s); return all(len(c) == 1 for c in scc(s)) and all(a != b for a, b, _ in s.E)
def is_topo(s, order): s = g(s); pos = {v: i for i, v in enumerate(order)}; return sorted(order, key=str) == sorted(s.V, key=str) and all(pos[a] < pos[b] for a, b, _ in s.E)
def topo_all(s): s = g(s); return [list(p) for p in permutations(s.V) if is_topo(s, p)]
def topo_queue(s):
    """Algoritmul cu grade interne și coadă; inițial și la vecini, în ordine crescătoare."""
    s = g(s); d = {v: degrees(s)[v][0] for v in s.V}; q = deque(v for v in s.V if d[v] == 0); out = []
    while q:
        u = q.popleft(); out.append(u)
        for v in s.adj[u]:
            d[v] -= 1
            if d[v] == 0: q.append(v)
    return out
def graphical(seq):
    """Există graf simplu cu gradele date? (Erdős–Gallai)"""
    d = sorted(seq, reverse=True); n = len(d)
    return min(d, default=0) >= 0 and sum(d) % 2 == 0 and all(sum(d[:k]) <= k * (k - 1) + sum(min(x, k) for x in d[k:]) for k in range(1, n + 1))
def bipartite(s):
    s = g(s); return any(all(c[a] != c[b] for a, b, _ in s.E) for m in product((0, 1), repeat=len(s.V)) for c in [dict(zip(s.V, m))])
def chromatic(s):
    s = g(s); return next(k for k in range(0 if not s.V else 1, len(s.V) + 1) if any(all(c[a] != c[b] for a, b, _ in s.E) for m in product(range(k), repeat=len(s.V)) for c in [dict(zip(s.V, m))]))
def spanning_trees(s):
    s = g(s); n = len(s.V)
    for t in combinations(s.E, n - 1):
        h = G('', False); h.V, h.E = s.V, list(t)
        if len(components(h)) == 1: yield t
def mst_cost(s): return min(sum(c for *_, c in t) for t in spanning_trees(s))
def mst_all(s): m = mst_cost(s); return [t for t in spanning_trees(s) if sum(c for *_, c in t) == m]
def kruskal(s):
    """Muchiile alese, în ordine; la costuri egale, în ordinea din text."""
    s = g(s); c = {v: v for v in s.V}; out = []
    for a, b, w in sorted(s.E, key=lambda e: e[2]):
        if c[a] != c[b]:
            out.append((a, b, w)); x, y = c[a], c[b]; c = {v: x if k == y else k for v, k in c.items()}
    return out
def prim(s, start):
    """Muchiile (din arbore, vârf nou, cost), în ordine; la egalitate, vârful nou cel mai mic."""
    s = g(s); M, out = {start}, []
    while len(M) < len(s.V):
        c, v, u = min((s.w[u, v], v, u) for u in M for v in s.adj[u] if v not in M); M.add(v); out.append((u, v, c))
    return out
def simple_paths(s, a, b):
    s = g(s)
    def go(p):
        if p[-1] == b: yield p; return
        for v in dict.fromkeys(s.adj[p[-1]]):
            if v not in p: yield from go(p + [v])
    return list(go([a]))
def cost(s, p): s = g(s); return sum(s.w[x, y] for x, y in zip(p, p[1:]))
def negative_cycle(s): s = g(s); d = floyd(s); return any(d[v, v] < 0 for v in s.V)
def floyd(s):
    s = g(s); d = {(a, b): 0 if a == b else inf for a in s.V for b in s.V}
    for (a, b), c in s.w.items(): d[a, b] = min(d[a, b], c)
    for k in s.V:
        for i in s.V:
            for j in s.V: d[i, j] = min(d[i, j], d[i, k] + d[k, j])
    return d
def floyd_after(s, ks):
    """Matricea (listă de linii) după etapele k din ks."""
    s = g(s); d = {(a, b): 0 if a == b else s.w.get((a, b), inf) for a in s.V for b in s.V}
    for k in ks: d = {(i, j): min(d[i, j], d[i, k] + d[k, j]) for i, j in d}
    return [[d[a, b] for b in s.V] for a in s.V]
def dist(s, a):
    """Distanțe minime din a (fără circuite negative)."""
    s = g(s); d = floyd(s); return {v: d[a, v] for v in s.V}
def dijkstra(s, a):
    """(ordinea selectării, d, tați, istoric al lui d după fiecare vârf selectat)"""
    s = g(s); d = {v: inf for v in s.V}; d[a] = 0; p = {v: None for v in s.V}; Q = set(s.V); order, hist = [], []
    while Q:
        u = min(Q, key=lambda v: (d[v], s.V.index(v)))
        if d[u] == inf: break
        Q.remove(u); order.append(u)
        for v in s.adj[u]:
            if v in Q and d[u] + s.w[u, v] < d[v]: d[v], p[v] = d[u] + s.w[u, v], u
        hist.append(dict(d))
    return order, d, p, hist
def bellman_ford(s, a, passes=None):
    """d după fiecare etapă; arcele se relaxează în ordinea din text (neorientat: ambele sensuri)."""
    s = g(s); d = {v: inf for v in s.V}; d[a] = 0; out = []
    for _ in range(len(s.V) - 1 if passes is None else passes):
        for x, y, c in s.E:
            if d[x] + c < d[y]: d[y] = d[x] + c
            if not s.directed and d[y] + c < d[x]: d[x] = d[y] + c
        out.append(dict(d))
    return out
def cut_capacity(s, X): s = g(s); return sum(c for a, b, c in s.E if a in X and b not in X)
def min_cuts(s, a, b):
    """(capacitatea minimă, toate mulțimile X cu acea capacitate)"""
    s = g(s); rest = [v for v in s.V if v not in (a, b)]; cs = [{a, *m} for k in range(len(rest) + 1) for m in combinations(rest, k)]
    m = min(cut_capacity(s, X) for X in cs); return m, [sorted(X, key=str) for X in cs if cut_capacity(s, X) == m]
def max_flow(s, a, b):
    """Valoarea fluxului maxim, ca tăietură minimă (forță brută, grafuri mici)."""
    return min_cuts(s, a, b)[0]
def edmonds_karp(s, a, b):
    """[(drum, capacitate reziduală)], cu BFS în ordine crescătoare a vecinilor; și fluxul final."""
    s = g(s); r = defaultdict(int); out = []
    for x, y, c in s.E: r[x, y] += c
    while True:
        p, q = {a: None}, deque([a])
        while q and b not in p:
            u = q.popleft()
            for v in s.V:
                if v not in p and r[u, v] > 0: p[v] = u; q.append(v)
        if b not in p: return out, {(x, y): c - r[x, y] for x, y, c in s.E}
        path = [b]
        while path[-1] != a: path.append(p[path[-1]])
        path.reverse(); f = min(r[e] for e in zip(path, path[1:]))
        for x, y in zip(path, path[1:]): r[x, y] -= f; r[y, x] += f
        out.append((path, f))
def matchings(s):
    s = g(s); E = [e[:2] for e in s.E]
    return [m for k in range(len(s.V) // 2 + 1) for m in combinations(E, k) if len(set(chain(*m))) == 2 * k]
def max_matching(s): return max(map(len, matchings(s)))
def euler(s):
    """'ciclu', 'lanț' sau 'nu' (circuit / drum la grafuri orientate); vârfurile izolate se ignoră."""
    s = g(s); used = {v for e in s.E for v in e[:2]}
    if sum(1 for c in components(s) if set(c) & used) > 1: return 'nu'
    d = degrees(s)
    if s.directed:
        x = sorted(o - i for i, o in d.values() if o != i); return 'ciclu' if not x else 'lanț' if x == [-1, 1] else 'nu'
    odd = sum(v % 2 for v in d.values()); return 'ciclu' if odd == 0 else 'lanț' if odd == 2 else 'nu'
def hamilton_paths(s): s = g(s); return [p for p in permutations(s.V) if all(e in s.w for e in zip(p, p[1:]))]
def hamiltonian(s): s = g(s); return len(s.V) >= 3 and any((p[-1], p[0]) in s.w for p in hamilton_paths(s))
def isomorphic(a, b):
    a, b = g(a), g(b); k = lambda x, y, dr: (x, y) if dr else tuple(sorted((x, y), key=str)); B = Counter(k(x, y, b.directed) for x, y, _ in b.E)
    return a.directed == b.directed and len(a.V) == len(b.V) and any(Counter(k(f[x], f[y], a.directed) for x, y, _ in a.E) == B for p in permutations(b.V) for f in [dict(zip(a.V, p))])
def complete(n): return G(' '.join(f'{i}-{j}' for i in range(1, n + 1) for j in range(i + 1, n + 1)))
def bip(p, q): return G(' '.join(f'x{i}-y{j}' for i in range(1, p + 1) for j in range(1, q + 1)))
def cycle(n): return G(' '.join(f'{i}-{i % n + 1}' for i in range(1, n + 1)))
def find_all(t, p): return [i for i in range(len(t) - len(p) + 1) if t[i:i + len(p)] == p]
def border(p, x):
    """Lungimea celui mai lung prefix al lui p care este sufix al lui x."""
    return max(k for k in range(min(len(p), len(x)) + 1) if x.endswith(p[:k]))
def automaton(p, alphabet): return [{c: border(p, p[:q] + c) for c in alphabet} for q in range(len(p) + 1)]
def edit(a, b, ins=1, dele=1, sub=1):
    """Matricea distanțelor de editare; linii = prefixe ale lui a."""
    d = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) + 1):
        for j in range(len(b) + 1):
            if i or j: d[i][j] = min(([d[i-1][j] + dele] if i else []) + ([d[i][j-1] + ins] if j else []) + ([d[i-1][j-1] + (a[i-1] != b[j-1]) * sub] if i and j else []))
    return d
