from harness import *
from af import *

same('adiacrac', 3)
same('a', 0, 'o literă')

random.seed(1)
for _ in range(200):
    n = random.randint(1, 12); s = ''.join(random.choice('abcde'[:random.randint(1, 5)]) for _ in range(n))
    d = [inf] * n; d[0] = 0
    nb = lambda i, j: abs(i - j) == 1 or s[i] == s[j] and i != j and s[i] not in s[min(i, j) + 1:max(i, j)]
    for _ in range(n):
        for i in range(n):
            for j in range(n):
                if nb(i, j): d[j] = min(d[j], d[i] + 1)
    check(int(run(s + '\n')) == d[-1], 'mutări', s)
print('ok aleator')
