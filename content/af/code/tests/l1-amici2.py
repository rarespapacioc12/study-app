from harness import *
from af import *

same('3\n1 0\n4 3\n1 2\n2 3\n3 4\n5 4\n1 2\n2 3\n3 4\n4 5\n', '0 2 3', 'exemplu propriu')

random.seed(1)
def days(n, es):
    """Simulare: vestea trece la toți prietenii, apoi prietenii prietenilor devin prieteni."""
    A = [{v} for v in range(n + 1)]
    for x, y in es: A[x].add(y); A[y].add(x)
    goal = {1}
    while True:
        g2 = set().union(*(A[v] for v in goal))
        if g2 == goal: break
        goal = g2
    know, k = {1}, 0
    while know != goal:
        know = set().union(*(A[v] for v in know)); A = [set().union(*(A[w] for w in A[v])) for v in range(n + 1)]; k += 1
    return k
for _ in range(120):
    tests = []
    for _ in range(random.randint(1, 4)):
        n = random.randint(1, 12); tests.append((n, rand_graph(n, random.randint(0, n + 1), connected=random.random() < .7)))
    text = f'{len(tests)}\n' + ''.join(f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es) for n, es in tests)
    check([int(x) for x in run(text).split()] == [days(n, es) for n, es in tests], 'zile', text)
print('ok aleator')
