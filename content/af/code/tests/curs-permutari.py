from harness import *
from af import *

def verifica(M, p):
    n = len(M); text = f'{n}\n' + ''.join(' '.join(map(str, l)) + '\n' for l in M)
    r = [list(map(int, l.split())) for l in run(text).splitlines()]
    check(r[0] == [p] and len(r) == p + 1, 'număr', text)
    check(all(sorted(x) == list(range(1, n + 1)) for x in r[1:]), 'permutări', text)
    S = [[sum(x[i] == j + 1 for x in r[1:]) for j in range(n)] for i in range(n)]
    check(S == M, 'suma permutărilor', text)

# matricea din slide-ul 4, Cursul 9.2
verifica([[1, 0, 1, 0], [0, 1, 1, 0], [1, 0, 0, 1], [0, 1, 0, 1]], 2)
same('4\n1 0 1 0\n0 1 1 0\n1 0 0 1\n0 1 0 1\n', '2 1 3 4 2 3 2 1 4')
# serata din Cursul 9.1, slide-ul 7
verifica([[0, 1, 1, 1], [1, 1, 0, 1], [1, 0, 1, 1], [1, 1, 1, 0]], 3)

random.seed(1)
for _ in range(200):
    n = random.randint(1, 7); p = random.randint(1, n)
    M = [[int((i + j) % n < p) for j in range(n)] for i in range(n)]
    random.shuffle(M)
    for _ in range(30):                      # schimburi care păstrează sumele pe linii și coloane
        a, b, c, d = (random.randrange(n) for _ in range(4))
        if M[a][c] and M[b][d] and not M[a][d] and not M[b][c]: M[a][c] = M[b][d] = 0; M[a][d] = M[b][c] = 1
    verifica(M, p)
print('ok aleator')
