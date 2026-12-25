from harness import *
for i in range(100):
    a, b = ('ping', 'pong') if i % 2 else ('pong', 'ping')
    p, q = start(a), start(b); r = {a: p.communicate(timeout=10), b: q.communicate(timeout=10)}
    check(r['ping'][0] == 'Process1 received: Pong from process 2\n' and r['pong'][0] == 'Process2 received: Ping from process 1\n' and p.returncode == q.returncode == 0, 'dialog', r)
ok('100 de dialoguri, în ambele ordini de pornire'); run(code=1); ok('argument lipsă')
