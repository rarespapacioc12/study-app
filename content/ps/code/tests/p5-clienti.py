from harness import *
m = program()
import random
random.seed(5); bune = 0
for _ in range(300):
    n = random.randint(1, 5); p = [F(random.randint(0, 12), 12) for _ in range(n)]
    # enumerarea tuturor combinațiilor de clienți
    e1 = e2 = F(0)
    for w in product((0, 1), repeat=n):
        q = F(1)
        for a, b in zip(w, p): q *= b if a else 1 - b
        e1 += q * sum(w); e2 += q * sum(w)**2
    M, V = m['momente'](p); mx = M - M * M / n
    bune += (M, V) == (e1, e2 - e1**2) and M == sum(p) and V == sum(x * (1 - x) for x in p) and V <= mx and ((V == mx) == (len(set(p)) == 1))
ok('300 de cazuri', bune == 300)
