from harness import *
from af import *

same('ACACAACBBACAB\nACAB\n', 'pozitii: 9 comparatii: 22', 'slide 14')
same('AAAAAAAAAAAAB\nAAAB\n', 'pozitii: 9 comparatii: 40', 'slide 16')

random.seed(1)
for _ in range(200):
    S = ''.join(random.choices('AB', k=random.randint(1, 14))); P = ''.join(random.choices('AB', k=random.randint(1, 5)))
    comp = sum(next((k + 1 for k in range(len(P)) if S[i + k] != P[k]), len(P)) for i in range(len(S) - len(P) + 1))
    check(run(f'{S}\n{P}\n').split() == ['pozitii:', *map(str, find_all(S, P)), 'comparatii:', str(comp)], 'căutare', f'{S} {P}')
print('ok aleator')
