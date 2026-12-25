from harness import *
from so import *
def text(h): return ''.join(f'{p}: ' + ' '.join('-' if x is None else str(x) for x in fr) + (' PF' if f else '') + '\n' for p, fr, f in h) + f'page faults: {faults(h)}\n'
S = '7 0 1 2 0 3 0 4 2 3 0 3 0 3 2 1 2 0 1 7 0 1'
o, _ = run(3, *S.split()); check(o == text(fifo(S, 3)) and o.endswith('page faults: 15\n'), 'șirul din curs', o); ok('șirul din curs')
random.seed(3)
for _ in range(300):
    s = [random.randint(0, 7) for _ in range(random.randint(1, 25))]; n = random.randint(1, 6)
    o, _ = run(n, *s); check(o == text(fifo(s, n)), f'{n} {s}', o)
ok('300 de șiruri aleatoare')
for bad in ([], [3], [0, 1], [3, 'x']): run(*bad, code=1)
ok('erori')
