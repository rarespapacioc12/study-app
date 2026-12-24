from harness import *
from af import *

def verifica(n, es, s, t, elimina=True):
    text = f'{n} {len(es)} {s} {t}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    r = [list(map(int, l.split())) for l in run(text).splitlines()]
    k = r[0][0]; drumuri, taie = r[1:k + 1], [tuple(x) for x in r[k + 1:]]
    arce = [e for d in drumuri for e in zip(d, d[1:])]
    check(all(d[0] == s and d[-1] == t and len(set(d)) == len(d) for d in drumuri), 'drumuri elementare', text)
    check(len(set(arce)) == len(arce) and set(arce) <= set(es), 'arc-disjuncte', text)
    check(len(taie) == k and set(taie) <= set(es), 'mărimea separatorului', text)
    # k drumuri disjuncte și k arce care separă: ambele sunt optime
    rest = [e for e in es if e not in taie]
    ajung, st = {s}, [s]
    while st:
        u = st.pop()
        for x, y in rest:
            if x == u and y not in ajung: ajung.add(y); st.append(y)
    check(t not in ajung, 'separă', text)
    return k, taie

# graful din slide-ul 93 (s = 9, t = 10)
g9 = [(9, 1), (9, 2), (9, 3), (1, 5), (2, 5), (3, 7), (5, 6), (5, 8), (6, 4), (6, 10), (4, 10), (4, 8), (7, 8), (8, 10)]
k, taie = verifica(10, g9, 9, 10)
check(k == 2 and taie == [(5, 6), (8, 10)], 'slide 93')
print('ok slide 93:', run(f'10 14 9 10\n' + ''.join(f'{x} {y}\n' for x, y in g9)).splitlines())

random.seed(1)
for _ in range(300):
    n = random.randint(2, 7)
    es = rand_graph(n, random.randint(0, 20), directed=True)
    s, t = random.sample(range(1, n + 1), 2)
    verifica(n, es, s, t)
print('ok aleator')
