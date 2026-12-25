"""Algoritmi de referință pentru verificarea conținutului de la Sisteme de operare.

Planificare: procesele se scriu ca text „P1:0:8 P2:1:4” (nume:sosire:durată) sau „P1:0:8:3” (cu prioritate;
număr mai mic = prioritate mai mare). „P1:24” înseamnă sosire 0. O planificare este o listă de segmente (nume, start, sfârșit).
La egalitate câștigă cine a sosit primul, apoi ordinea din text. La Round-Robin, un proces sosit exact când expiră cuanta
intră în coadă înaintea celui întrerupt.
"""
from collections import deque, OrderedDict, Counter
from fractions import Fraction
from itertools import permutations, product
from math import ceil, floor, log2, inf
import heapq

# ---------- planificarea CPU ----------
def procs(s):
    out = []
    for i, t in enumerate(s.split()):
        x = t.split(':'); nums = [Fraction(v) for v in x[1:]]
        if len(nums) == 1: nums = [Fraction(0)] + nums
        out.append((x[0], nums[0], nums[1], nums[2] if len(nums) > 2 else 0, i))
    return out
def _num(x): return int(x) if Fraction(x).denominator == 1 else float(x)
def _add(seg, p, a, b):
    if a == b: return
    if seg and seg[-1][0] == p and seg[-1][2] == a: seg[-1] = (p, seg[-1][1], b)
    else: seg.append((p, a, b))
def _choose(ps, key, preempt):
    left = {p[0]: p[2] for p in ps}; t = Fraction(0); seg = []
    while any(left.values()):
        ready = [p for p in ps if p[1] <= t and left[p[0]] > 0]
        nxt = min([p[1] for p in ps if p[1] > t], default=None)
        if not ready: _add(seg, '-', t, nxt); t = nxt; continue
        p = min(ready, key=lambda p: (key(p, left), p[1], p[4]))
        if preempt and seg and seg[-1][0] != p[0]:   # la egalitate nu se întrerupe procesul curent
            cur = next((q for q in ready if q[0] == seg[-1][0]), None)
            if cur and key(cur, left) == key(p, left): p = cur
        end = t + left[p[0]]
        if preempt and nxt is not None: end = min(end, nxt)
        left[p[0]] -= end - t; _add(seg, p[0], t, end); t = end
    return [(a, _num(b), _num(c)) for a, b, c in seg]
def fcfs(s): return _choose(procs(s), lambda p, l: p[1], False)
def sjf(s): return _choose(procs(s), lambda p, l: p[2], False)
def srtf(s): return _choose(procs(s), lambda p, l: l[p[0]], True)
def prio(s, preempt=False): return _choose(procs(s), lambda p, l: p[3], preempt)
def rr(s, q, merge=True):
    """Round-Robin; merge=False păstrează separat cuantele consecutive ale aceluiași proces."""
    ps = sorted(procs(s), key=lambda p: (p[1], p[4])); left = {p[0]: p[2] for p in ps}; t = Fraction(0); seg = []; Q = deque(); i = 0
    while any(left.values()):
        while i < len(ps) and ps[i][1] <= t: Q.append(ps[i][0]); i += 1
        if not Q: _add(seg, '-', t, ps[i][1]); t = ps[i][1]; continue
        p = Q.popleft(); d = min(Fraction(q), left[p]); left[p] -= d
        _add(seg, p, t, t + d) if merge else seg.append((p, t, t + d)); t += d
        while i < len(ps) and ps[i][1] <= t: Q.append(ps[i][0]); i += 1
        if left[p]: Q.append(p)
    return [(a, _num(b), _num(c)) for a, b, c in seg]
def prio_rr(s, q):
    """Prioritate, cu Round-Robin între procesele de aceeași prioritate; toate sosesc la 0 (C5:27)."""
    seg, t = [], 0
    ps = procs(s)
    for k in sorted({p[3] for p in ps}):
        for n, a, b in rr(' '.join(f'{p[0]}:{p[2]}' for p in ps if p[3] == k), q): seg.append((n, a + t, b + t))
        t = seg[-1][2]
    return seg
def mlfq(s, quanta=(8, 16)):
    """Coadă multinivel cu feedback (C5:32): cuante pe niveluri, ultimul nivel FCFS; sosire la nivelul 0; un nivel superior întrerupe unul inferior,
    iar procesul întrerupt rămâne în fața cozii lui, cu restul de cuantă."""
    ps = sorted(procs(s), key=lambda p: (p[1], p[4])); left = {p[0]: p[2] for p in ps}; Q = [deque() for _ in range(len(quanta) + 1)]
    used = {p[0]: Fraction(0) for p in ps}; t = Fraction(0); seg = []; i = 0
    while any(left.values()):
        while i < len(ps) and ps[i][1] <= t: Q[0].append(ps[i][0]); i += 1
        l = next((k for k in range(len(Q)) if Q[k]), None)
        if l is None: _add(seg, '-', t, ps[i][1]); t = ps[i][1]; continue
        p = Q[l][0]; d = left[p]
        if l < len(quanta): d = min(d, quanta[l] - used[p])
        if l > 0 and i < len(ps): d = min(d, ps[i][1] - t)
        left[p] -= d; used[p] += d; _add(seg, p, t, t + d); t += d
        if not left[p]: Q[l].popleft()
        elif l < len(quanta) and used[p] == quanta[l]: Q[l].popleft(); used[p] = Fraction(0); Q[l + 1].append(p)
    return [(a, _num(b), _num(c)) for a, b, c in seg]
def gantt(seg):
    """Textul pentru blocul ```gantt."""
    return ' '.join(f'{p}:{a}-{b}' for p, a, b in seg)
def metrics(s, seg):
    """{proces: (așteptare, turnaround, răspuns)}"""
    out = {}
    for n, a, b, _, _ in procs(s):
        mine = [x for x in seg if x[0] == n]; end = max(x[2] for x in mine)
        out[n] = tuple(_num(Fraction(v)) for v in (Fraction(end) - a - b, Fraction(end) - a, Fraction(min(x[1] for x in mine)) - a))
    return out
def avg(s, seg, what='wait'):
    m = metrics(s, seg); k = {'wait': 0, 'turnaround': 1, 'response': 2}[what]
    return round(float(sum(Fraction(v[k]) for v in m.values()) / len(m)), 4)
def predict(bursts, alpha=0.5, tau0=10):
    """Media exponențială: [tau0, tau1, ...]"""
    out = [tau0]
    for t in bursts: out.append(alpha * t + (1 - alpha) * out[-1])
    return out
def realtime(tasks, end, algo='rm'):
    """Sarcini periodice „P1:50:20 P2:100:35” (nume:perioadă:durată), termen = sfârșitul perioadei; algo „rm” sau „edf”. (planificare, termene ratate)"""
    T = [(x.split(':')[0], int(x.split(':')[1]), int(x.split(':')[2])) for x in tasks.split()]; jobs, seg, miss = [], [], []
    for t in range(end):
        for k, (n, p, c) in enumerate(T):
            if t % p == 0: jobs.append([n, t + p, c, p, k])
        for j in jobs:
            if j[1] == t and j[2] > 0: miss.append((j[0], t))
        ready = [j for j in jobs if j[2] > 0]
        if not ready: _add(seg, '-', t, t + 1); continue
        j = min(ready, key=lambda j: ((j[3], j[4]) if algo == 'rm' else (j[1], 0 if seg and seg[-1][0] == j[0] else 1, j[4])))
        j[2] -= 1; _add(seg, j[0], t, t + 1)
    miss += [(j[0], end) for j in jobs if j[1] == end and j[2] > 0]
    return seg, sorted(set(miss), key=lambda x: x[1])
def amdahl(serial, cores): return round(1 / (serial + (1 - serial) / cores), 4)

# ---------- deadlock ----------
def _le(a, b): return all(x <= y for x, y in zip(a, b))
def need(alloc, mx): return [[m - a for a, m in zip(r, s)] for r, s in zip(alloc, mx)]
def safe(avail, alloc, mx=None, need_=None):
    """O secvență sigură (indici, mereu cel mai mic posibil) sau None."""
    nd = need_ or need(alloc, mx); work = list(avail); fin = [False] * len(alloc); seq = []
    while True:
        i = next((i for i in range(len(alloc)) if not fin[i] and _le(nd[i], work)), None)
        if i is None: return seq if all(fin) else None
        work = [w + a for w, a in zip(work, alloc[i])]; fin[i] = True; seq.append(i)
def is_safe_seq(avail, alloc, mx, seq):
    nd = need(alloc, mx); work = list(avail)
    for i in seq:
        if not _le(nd[i], work): return False
        work = [w + a for w, a in zip(work, alloc[i])]
    return sorted(seq) == list(range(len(alloc)))
def request(avail, alloc, mx, i, req):
    """„acordat”, „eroare: peste Need”, „așteaptă: peste Available” sau „așteaptă: stare nesigură”."""
    if not _le(req, need(alloc, mx)[i]): return 'eroare: peste Need'
    if not _le(req, avail): return 'așteaptă: peste Available'
    al = [list(r) for r in alloc]; al[i] = [a + r for a, r in zip(al[i], req)]
    return 'acordat' if safe([a - r for a, r in zip(avail, req)], al, mx) is not None else 'așteaptă: stare nesigură'
def deadlocked(avail, alloc, req):
    """Indicii firelor blocate, după algoritmul de detecție (C8:36)."""
    work = list(avail); fin = [not any(r) for r in alloc]
    while True:
        i = next((i for i in range(len(alloc)) if not fin[i] and _le(req[i], work)), None)
        if i is None: return [i for i, f in enumerate(fin) if not f]
        work = [w + a for w, a in zip(work, alloc[i])]; fin[i] = True
def has_cycle(arcs):
    """Circuit într-un graf orientat scris „T1>R1 R1>T2”."""
    adj = {}
    for a in arcs.split(): x, y = a.split('>'); adj.setdefault(x, []).append(y); adj.setdefault(y, [])
    state = {}
    def go(u):
        state[u] = 1
        for v in adj[u]:
            if state.get(v) == 1 or (v not in state and go(v)): return True
        state[u] = 2; return False
    return any(u not in state and go(u) for u in adj)

# ---------- memoria principală ----------
def fit(holes, reqs, how='first'):
    """Alocare contiguă: goluri și cereri; întoarce (indicele golului pentru fiecare cerere sau None, golurile rămase)."""
    h = list(holes); out = []
    for r in reqs:
        c = [i for i, x in enumerate(h) if x >= r]
        if not c: out.append(None); continue
        i = c[0] if how == 'first' else min(c, key=lambda i: (h[i], i)) if how == 'best' else min(c, key=lambda i: (-h[i], i))
        h[i] -= r; out.append(i)
    return out, h
def split(addr, page): return addr // page, addr % page
def translate(addr, page, table):
    """Adresa fizică, sau „page fault” dacă pagina lipsește din tabel (dict sau listă, None = invalid)."""
    p, d = split(addr, page); f = table.get(p) if isinstance(table, dict) else table[p] if p < len(table) else None
    return 'page fault' if f is None else f * page + d
def internal(size, page): return (page - size % page) % page
def eat(hit, mem, tlb=0, levels=1):
    """Timp efectiv cu TLB: la ratare se mai fac `levels` accesuri la tabela de pagini."""
    return round(hit * (tlb + mem) + (1 - hit) * (tlb + mem * (levels + 1)), 6)
def eat_fault(p, mem, service): return round((1 - p) * mem + p * service, 6)

# ---------- memoria virtuală ----------
def refs(s): return [int(x) for x in s.replace(',', ' ').split()] if isinstance(s, str) else list(s)
def _pages(s, n, victim):
    s = refs(s); fr = [None] * n; hist = []
    st = {'time': 0, 'loaded': {}, 'used': {}}
    for i, p in enumerate(s):
        fault = p not in fr
        if fault:
            k = fr.index(None) if None in fr else fr.index(victim(fr, i, s, st)); fr[k] = p; st['loaded'][p] = i
        st['used'][p] = i; hist.append((p, tuple(fr), fault))
    return hist
def fifo(s, n): return _pages(s, n, lambda fr, i, s, st: min(fr, key=lambda p: st['loaded'][p]))
def lru(s, n): return _pages(s, n, lambda fr, i, s, st: min(fr, key=lambda p: st['used'][p]))
def opt(s, n):
    """La egalitate (pagini nefolosite niciodată), cea încărcată prima."""
    return _pages(s, n, lambda fr, i, s, st: max(fr, key=lambda p: (s.index(p, i) if p in s[i:] else inf, -st['loaded'][p])))
def clock(s, n):
    """A doua șansă: bitul devine 1 la încărcare și la fiecare acces; acul avansează după înlocuire."""
    s = refs(s); fr, bit, hand, hist = [None] * n, [0] * n, 0, []
    for p in s:
        fault = p not in fr
        if fault:
            while fr[hand] is not None and bit[hand]: bit[hand] = 0; hand = (hand + 1) % n
            fr[hand] = p; bit[hand] = 1; hand = (hand + 1) % n
        else: bit[fr.index(p)] = 1
        hist.append((p, tuple(fr), fault))
    return hist
def faults(hist): return sum(h[2] for h in hist)
def table(hist):
    """Tabel Markdown cu starea cadrelor după fiecare referință."""
    n = len(hist[0][1]); r = ['| Referință | ' + ' | '.join(str(h[0]) for h in hist) + ' |', '|' + '---|' * (len(hist) + 1)]
    r += [f'| Cadru {k + 1} | ' + ' | '.join('' if h[1][k] is None else str(h[1][k]) for h in hist) + ' |' for k in range(n)]
    return '\n'.join(r + ['| Page fault | ' + ' | '.join('da' if h[2] else '' for h in hist) + ' |'])
def working_set(s, t, delta):
    """Paginile din ultimele `delta` referințe până la poziția t inclusiv (t de la 0)."""
    return sorted(set(refs(s)[max(0, t - delta + 1):t + 1]))
def buddy(total, size):
    """Dimensiunile obținute prin împărțiri, ultima este blocul dat: buddy(256, 21) = [256, 128, 64, 32]"""
    out = [total]
    while out[-1] // 2 >= size: out.append(out[-1] // 2)
    return out
def proportional(sizes, frames): return [s * frames // sum(sizes) for s in sizes]

# ---------- sincronizare: explorarea tuturor intercalărilor ----------
def interleave(progs, state, final=None, limit=200000):
    """Execută toate intercalările. `progs`: liste de pași; un pas este f(st, loc) care schimbă dict-urile (starea comună, variabilele firului)
    și întoarce None (treci mai departe), un indice (sări la pasul acela) sau False (blocat: pasul nu s-a executat).
    Întoarce mulțimea rezultatelor: final(stare) la terminare, „deadlock” dacă nimeni nu mai poate înainta."""
    final = final or (lambda st: tuple(sorted(st.items())))
    fz = lambda d: tuple(sorted((k, tuple(v) if isinstance(v, list) else v) for k, v in d.items()))
    seen, out = set(), set(); stack = [(dict(state), [0] * len(progs), [{} for _ in progs])]
    while stack:
        st, pc, loc = stack.pop(); key = (fz(st), tuple(pc), tuple(map(fz, loc)))
        if key in seen: continue
        seen.add(key)
        if len(seen) > limit: raise RuntimeError('prea multe stări')
        live = [i for i in range(len(progs)) if pc[i] < len(progs[i])]; moved = False
        if not live: out.add(final(st)); continue
        for i in live:
            s2 = {k: list(v) if isinstance(v, list) else v for k, v in st.items()}; l2 = [dict(x) for x in loc]; r = progs[i][pc[i]](s2, l2[i])
            if r is False: continue
            p2 = list(pc); p2[i] = pc[i] + 1 if r is None else r; moved = True; stack.append((s2, p2, l2))
        if not moved: out.add('deadlock')
    return out
