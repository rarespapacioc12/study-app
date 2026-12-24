"""Ajutor pentru teste: rulează programul compilat pe fișierele lui de intrare și ieșire."""
import os, random, subprocess
NAME = os.environ['NUME'].split('-', 1)[-1]

def run(inp, name=None):
    """Scrie <nume>.in (și îl dă și la stdin); întoarce <nume>.out sau, dacă nu există, ce s-a afișat."""
    n = name or NAME
    open(n + '.in', 'w').write(inp)
    if os.path.exists(n + '.out'): os.remove(n + '.out')
    r = subprocess.run(['./prog'], input=inp, capture_output=True, text=True, timeout=10)
    if r.returncode: raise SystemExit(f'FAIL cod {r.returncode} pentru:\n{inp}')
    return open(n + '.out').read() if os.path.exists(n + '.out') else r.stdout

def same(inp, expect, what='exemplu', name=None):
    """Compară ieșirea, fără să țină cont de spații."""
    got = run(inp, name)
    if got.split() != str(expect).split(): raise SystemExit(f'FAIL {what}:\n{inp}\nașteptat {expect}\nobținut {got}')
    print('ok', what)

def check(cond, what, inp=''):
    if not cond: raise SystemExit(f'FAIL {what}\n{inp}')

def rand_graph(n, m, directed=False, weights=None, connected=False):
    """Graf simplu aleator, noduri 1..n; întoarce o listă de muchii (x, y) sau (x, y, c)."""
    es = set()
    if connected:
        for v in range(2, n + 1): es.add((random.randint(1, v - 1), v))
    pairs = [(x, y) for x in range(1, n + 1) for y in range(1, n + 1) if (x != y if directed else x < y) and (x, y) not in es]
    es |= set(random.sample(pairs, min(len(pairs), max(0, m - len(es)))))
    es = list(es); random.shuffle(es)
    return es if weights is None else [(x, y, random.randint(*weights)) for x, y in es]
