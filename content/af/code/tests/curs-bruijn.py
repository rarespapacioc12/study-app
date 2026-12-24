from harness import *
from af import *

def bun(s, n, p):
    d = s + s[:n - 1] if n <= len(s) else (s * (n + 1))[:len(s) + n - 1]
    return len({d[i:i + n] for i in range(len(s))}) == p ** n

for p in range(1, 5):
    for n in range(1, 9):
        if p ** n > 5000: continue
        s = run(f'{n} {p}\n').strip()
        check(len(s) == p ** n and bun(s, n, p), f'n = {n}, p = {p}: {s}')
for n in (1, 2, 3):                          # forță brută: nu există un șir mai scurt
    check(not any(bun(''.join(s), n, 2) for L in range(1, 2 ** n) for s in product('01', repeat=L)), 'minim')
print('n = 3:', run('3 2\n').strip(), 'n = 4:', run('4 2\n').strip())
print('ok toate cazurile cu n < 9 și p < 5 (intrarea sunt două numere mici)')
