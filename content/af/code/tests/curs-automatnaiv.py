from harness import *
from af import *

def tab(P): return [str(r[c]) for r in automaton(P, [chr(x) for x in range(65, ord(max(P)) + 1)]) for c in r]
same('ACAB\n', '1 0 0  1 0 2  3 0 0  1 4 2  1 0 0', 'slide 81')

random.seed(1)
for _ in range(200):
    P = ''.join(random.choices('ABC', k=random.randint(1, 8))); check(run(P + '\n').split() == tab(P), 'tabel', P)
print('ok aleator')
