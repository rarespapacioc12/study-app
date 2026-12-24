from harness import *
from af import *

def reconstruibil(F, k):
    """Forță brută: ordonează fragmentele astfel încât vecinele să se suprapună pe k - 1 litere."""
    def go(ultim, rest):
        if not rest: return True
        return any(go(f, rest[:i] + rest[i + 1:]) for i, f in enumerate(rest) if ultim is None or ultim[1:] == f[:-1])
    return go(None, tuple(F))

def verifica(F, k):
    text = f'{len(F)} {k}\n' + '\n'.join(F) + '\n'
    r = run(text).strip()
    check((r != 'NU') == reconstruibil(F, k), 'răspuns', text)
    if r != 'NU': check(sorted(r[i:i + k] for i in range(len(r) - k + 1)) == sorted(F), 'fragmente', text)
    return r

print('exemplu:', verifica(['GCA', 'ATG', 'CAT', 'TGC', 'ATT'], 3))
random.seed(1); da = 0
for t in range(300):
    k = random.randint(2, 4); s = ''.join(random.choice('ACG') for _ in range(random.randint(k, k + 6)))
    F = [s[i:i + k] for i in range(len(s) - k + 1)] if t % 3 else [''.join(random.choice('AC') for _ in range(k)) for _ in range(random.randint(1, 6))]
    random.shuffle(F); da += verifica(F, k) != 'NU'
check(200 <= da < 300, 'cazuri variate')
print('ok aleator')
