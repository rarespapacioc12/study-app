from harness import *
from af import *

same('5 2\n0 3 7\n1 5 9\n3 6 8\n4 7 6\n6 8 5\n', '29 1 2 3 5', 'exemplul din PDF')
random.seed(1)
for _ in range(250):
    n, k = random.randint(1, 7), random.randint(1, 3); J = []
    for _ in range(n): a = random.randint(0, 7); J.append((a, random.randint(a + 1, 9), random.randint(1, 9)))
    ok = lambda S: all(sum(J[i][0] <= x < J[i][1] for i in S) <= k for x in range(9)); prof = lambda S: sum(J[i][2] for i in S)
    text = f'{n} {k}\n' + ''.join('%d %d %d\n' % j for j in J); o = list(map(int, run(text).split())); S = [i - 1 for i in o[1:]]
    check(o[0] == max(prof(S) for r in range(n + 1) for S in combinations(range(n), r) if ok(S)) == prof(S) and ok(S), 'profit', text)
print('ok aleator')
