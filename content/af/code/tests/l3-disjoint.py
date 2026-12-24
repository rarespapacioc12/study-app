from harness import *
from af import *

same('4 6\n1 1 2\n1 3 4\n2 1 3\n2 1 2\n1 1 3\n2 1 4\n', 'NU DA DA')

random.seed(1)
for _ in range(150):
    n = random.randint(1, 8); part = [{i} for i in range(1, n + 1)]; ops, exp = [], []
    for _ in range(random.randint(1, 20)):
        t, x, y = random.randint(1, 2), random.randint(1, n), random.randint(1, n); ops.append(f'{t} {x} {y}')
        a = next(s for s in part if x in s); b = next(s for s in part if y in s)
        if t == 2: exp.append('DA' if a is b else 'NU')
        elif a is not b: part.remove(b); a |= b
    inp = f'{n} {len(ops)}\n' + '\n'.join(ops) + '\n'
    check(run(inp).split() == exp, 'răspunsuri', inp)
print('ok aleator')
