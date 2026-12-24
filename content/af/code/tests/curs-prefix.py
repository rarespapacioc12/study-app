from harness import *
from af import *

same('ABABABAC\nABABAC\n', 'pi: 0 0 1 2 3 0 pozitii: 2', 'slide 30')
same('ACACACAB\nACACAB\n', 'pi: 0 0 1 2 3 0 pozitii: 2', 'slide 22')

random.seed(1)
for _ in range(250):
    S = ''.join(random.choices('AB', k=random.randint(1, 20))); P = ''.join(random.choices('AB', k=random.randint(1, 7)))
    pi = [max(k for k in range(i) if P[:k] == P[i - k:i]) for i in range(1, len(P) + 1)]
    check(run(f'{S}\n{P}\n').split() == ['pi:', *map(str, pi), 'pozitii:', *map(str, find_all(S, P))], 'prefix', f'{S} {P}')
print('ok aleator')
