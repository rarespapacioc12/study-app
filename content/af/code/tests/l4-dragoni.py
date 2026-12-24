from harness import *

E1 = '5 6\n6 3 13 20 26\n1 2 5\n1 3 7\n1 5 10\n2 3 6\n3 4 5\n3 5 14\n'
same('2\n' + E1, '28')
same('1\n' + E1, '20', 'cerința 1')

random.seed(1)
done = 0
while done < 150:
    n = random.randint(1, 6)
    es = rand_graph(n, random.randint(0, 9), weights=(1, 9)); D = [0] + [random.randint(1, 9) for _ in range(n)]
    # referință: stări (insulă, dragon), Bellman-Ford; în orice insulă poți lua dragonul de acolo
    d = {(1, 1): 0}; ch = True
    while ch:
        ch = False
        for (x, g), v in list(d.items()):
            new = [((x, x), v)] + [((b if a == x else a, g), v + c) for a, b, c in es if x in (a, b) and c <= D[g]]
            for s, c in new:
                if c < d.get(s, 10**9): d[s] = c; ch = True
    ends = [v for (x, _), v in d.items() if x == n]
    # cerința 1: insulele la care se ajunge doar cu dragonul din 1
    R = {1}
    for _ in range(n):
        for a, b, c in es:
            if c <= D[1] and (a in R or b in R): R |= {a, b}
    text = f'{n} {len(es)}\n{" ".join(map(str, D[1:]))}\n' + ''.join('%d %d %d\n' % e for e in es)
    check(run('1\n' + text).split() == [str(max(D[i] for i in R))], 'cerința 1', text)
    if ends: check(run('2\n' + text).split() == [str(min(ends))], 'cerința 2', text); done += 1
print('ok aleator')
