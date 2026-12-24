from harness import *
from af import *

def exista(n, a, b):
    """Forță brută: alege succesorii fiecărui vârf."""
    def go(i, rest):
        if i == n: return not any(rest)
        return any(go(i + 1, [r - (j in S) for j, r in enumerate(rest)])
                   for S in combinations([j for j in range(n) if j != i and rest[j]], a[i]))
    return go(0, list(b))

# exemplul din slide-ul 65
same('3\n1 0 2\n1 1 1\n', '3 1 3 3 1 3 2')
same('2\n2 0\n1 1\n', 'NU', 'fără buclă')
same('3\n0 0 0\n0 0 0\n', '0', 'fără arce')

random.seed(1); da = 0
for k in range(300):
    n = random.randint(1, 5)
    if k % 2:
        a, b = [[random.randint(0, n - 1) for _ in range(n)] for _ in 'ab']
    else:
        E = [(i, j) for i in range(n) for j in range(n) if i != j and random.random() < .5]
        a, b = [sum(i == v for i, _ in E) for v in range(n)], [sum(j == v for _, j in E) for v in range(n)]
        if k % 4: random.shuffle(b)
    text = f'{n}\n{" ".join(map(str, a))}\n{" ".join(map(str, b))}\n'
    r = run(text).split()
    if r == ['NU']: check(not exista(n, a, b), 'există graf', text); continue
    da += 1
    E = list(zip(map(int, r[1::2]), map(int, r[2::2])))
    check(len(set(E)) == len(E) == int(r[0]) and all(x != y for x, y in E), 'graf simplu', text)
    check(a == [sum(x == v for x, _ in E) for v in range(1, n + 1)] and b == [sum(y == v for _, y in E) for v in range(1, n + 1)], 'grade', text)
check(50 < da < 290, 'cazuri variate')
print('ok aleator')
