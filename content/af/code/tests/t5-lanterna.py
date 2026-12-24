from harness import *

same('10 10\n1 0 0 1 0 0 0 0 0 0\n30\n4 9 58 0\n9 2 85 0\n6 1 67 0\n8 6 81 0\n3 6 83 0\n9 7 55 0\n5 4 83 0\n2 10 63 0\n8 9 57 0\n5 6 65 0\n5 7 74 0\n7 8 75 0\n1 9 75 0\n5 8 96 0\n6 2 78 0\n3 8 66 0\n1 4 94 0\n5 3 72 0\n10 3 87 0\n7 1 99 0\n6 4 94 0\n4 7 64 0\n4 2 88 0\n10 6 72 0\n3 7 59 0\n4 8 71 0\n6 7 98 0\n10 4 75 0\n5 9 70 0\n1 8 54 0\n', '139 0')
# 1-2-3 consumă 5 și durează 2; 1-3 direct consumă 1 și durează 9; în 2 se reîncarcă
same('3 9\n1 1 0\n3\n1 2 1 3\n2 3 1 2\n1 3 9 1\n', '2 3', 'reîncărcare')

random.seed(1)
def timp(n, es, pr, w):
    d = {(1, w): 0}; ch = True   # Bellman-Ford pe stări (vârf, energie)
    while ch:
        ch = False
        for (x, e), t in list(d.items()):
            for a, b, tt, c in es:
                if x in (a, b) and e >= c:
                    y = b if x == a else a; s = (y, w if pr[y - 1] else e - c)
                    if t + tt < d.get(s, 10**9): d[s] = t + tt; ch = True
    return min((t for (x, _), t in d.items() if x == n), default=None)
done = 0
while done < 150:
    n = random.randint(1, 5); k = random.randint(0, 8)
    es = [(a, b, random.randint(1, 9), random.randint(0, 5)) for a, b in rand_graph(n, random.randint(0, 8), connected=True)]
    pr = [random.randint(0, 1) for _ in range(n)]
    T = timp(n, es, pr, k)
    if T is None: continue
    W = next(w for w in range(k + 1) if timp(n, es, pr, w) == T)
    text = f'{n} {k}\n{" ".join(map(str, pr))}\n{len(es)}\n' + ''.join('%d %d %d %d\n' % e for e in es)
    check(run(text).split() == [str(T), str(W)], 'timp și capacitate', text); done += 1
print('ok aleator')
