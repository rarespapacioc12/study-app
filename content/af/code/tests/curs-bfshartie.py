from harness import *
from af import *

same('8 9 s\ns w\ns r\nw t\nw x\nr v\nt x\nt u\nx y\nu y\n', 's: w r  w: r t x  r: t x v  t: x v u  x: v u y  v: u y  u: y  y:  r 1 s  s 0 -  t 2 w  u 3 t  v 2 r  w 1 s  x 2 w  y 3 x', 'graful din curs')

random.seed(1)
for _ in range(150):
    n = random.randint(1, 7); es = sorted(tuple(sorted(e)) for e in rand_graph(n, random.randint(0, 11))); s = random.randint(1, n)
    text = f'{n} {len(es)} {s}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    order, d, p = bfs(' '.join([*map(str, range(1, n + 1)), *(f'{x}-{y}' for x, y in es)]), s)
    l = run(text).strip('\n').split('\n')
    check([int(r.split(':')[0]) for r in l[:len(order)]] == order, 'ordine', text)
    check(sorted(l[len(order):]) == sorted(f'{v} {d[v]} {p[v] or "-"}' for v in d), 'd și tata', text)
print('ok aleator')
