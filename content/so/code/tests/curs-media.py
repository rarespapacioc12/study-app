from harness import *
from so import *
def f(a, tau, b):
    out, _ = run(a, tau, *b); check(out.split() == [f'{x:.2f}' for x in predict(b, a, tau)], f'{a} {tau} {b}', out); return out
check(f(0.5, 10, [6, 4, 6, 4, 13, 13, 13]).split() == '10.00 8.00 6.00 6.00 5.00 9.00 11.00 12.00'.split(), 'C5:17')
for a in (0, 0.5, 1): f(a, 12, [8, 12, 4, 4])
run(code=1); run(2, 10, 5, code=1)
ok('media exponențială: figura din curs, alfa 0, 0.5, 1, erori')
