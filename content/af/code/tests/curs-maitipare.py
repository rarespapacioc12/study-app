from harness import *
from af import *

same('GTCTCTGATCTA\n4\nTCT\nGA\nCTA\nAAA\n', 'TCT: 3 GA: 1 CTA: 1 AAA: 0')

random.seed(1)
for _ in range(150):
    S = ''.join(random.choices('AB', k=random.randint(1, 15))); Ps = [''.join(random.choices('AB', k=random.randint(1, 5))) for _ in range(random.randint(1, 5))]
    t = f'{S}\n{len(Ps)}\n' + '\n'.join(Ps) + '\n'; check(run(t).split() == ' '.join(f'{P}: {len(find_all(S, P))}' for P in Ps).split(), 'tipare', t)
print('ok aleator')
