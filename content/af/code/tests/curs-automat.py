from harness import *
from af import *

def tab(P): return [str(r[c]) for r in automaton(P, [chr(x) for x in range(65, ord(max(P)) + 1)]) for c in r]
same('ACACAACBBACAB\nACAB\n', '1 0 0  1 0 2  3 0 0  1 4 2  1 0 0  pozitii: 9', 'slide 62 și 81')
same('ABABABAC\nABABAC\n', '1 0 0  1 2 0  3 0 0  1 4 0  5 0 0  1 4 6  1 0 0  pozitii: 2', 'ABABAC')

random.seed(1)
for _ in range(250):
    S = ''.join(random.choices('ABC', [3, 3, 1], k=random.randint(1, 20))); P = ''.join(random.choices('ABC', [3, 3, 1], k=random.randint(1, 6)))
    check(run(f'{S}\n{P}\n').split() == tab(P) + ['pozitii:', *map(str, find_all(S, P))], 'automat', f'{S} {P}')
print('ok aleator')
