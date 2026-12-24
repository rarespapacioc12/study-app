from harness import *
from af import *

same('AB 2\n1 0\n0 0\n1 1\nABBAAA ABBA AA B\n', 'ABBAAA: stare 1, acceptat ABBA: stare 1, acceptat AA: stare 0, respins B: stare 0, respins', 'slide 34')
same('ABC 5\n1 0 0\n1 0 2\n3 0 0\n1 4 2\n1 0 0\n1 4\nACAC BCACAB\n', 'ACAC: stare 2, respins BCACAB: stare 4, acceptat', 'slide 35')

random.seed(1)
for _ in range(120):
    P = ''.join(random.choices('ABC', k=random.randint(1, 4))); m = len(P); T = automaton(P, 'ABC')
    W = [''.join(random.choices('ABC', k=random.randint(1, 9))) for _ in range(4)]
    t = f'ABC {m + 1}\n' + ''.join(' '.join(str(r[c]) for c in 'ABC') + '\n' for r in T) + f'1 {m}\n' + ' '.join(W) + '\n'
    check(run(t).split() == ' '.join(f'{w}: stare {border(P, w)}, ' + ('acceptat' if w.endswith(P) else 'respins') for w in W).split(), 'stări', t)
for _ in range(60):   # număr impar de A la final, verificat direct
    w = ''.join(random.choices('AB', k=random.randint(1, 9))); odd = (len(w) - len(w.rstrip('A'))) % 2
    check(('acceptat' in run(f'AB 2\n1 0\n0 0\n1 1\n{w}\n')) == bool(odd), 'impar', w)
print('ok aleator')
