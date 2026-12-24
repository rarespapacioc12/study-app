from harness import *

same('15\n1 2 3 4\nabccabcbacbabcb\n', '11')

random.seed(1)
for it in range(200):
    n = 1 if it == 0 else random.randint(1, 9)
    a, b, c, d = (random.randint(0 if it % 5 == 0 else 1, 9) for _ in range(4))
    s = ''.join(random.choice('abz'[:random.randint(1, 3)]) for _ in range(n))
    # referință: matricea costurilor, apoi Floyd-Warshall; saltul se face la cea mai apropiată literă egală
    D = [[0 if i == j else 10**9 for j in range(n)] for i in range(n)]
    for i in range(n):
        if i + 1 < n: D[i][i+1] = min(D[i][i+1], a); D[i+1][i] = min(D[i+1][i], b)
        j = s.find(s[i], i + 1)
        if j != -1: D[i][j] = min(D[i][j], c); D[j][i] = min(D[j][i], d)
    for k in range(n):
        for i in range(n):
            for j in range(n): D[i][j] = min(D[i][j], D[i][k] + D[k][j])
    text = f'{n}\n{a} {b} {c} {d}\n{s}\n'
    check(run(text).split() == [str(D[0][n-1])], 'cost', text)
print('ok aleator')
