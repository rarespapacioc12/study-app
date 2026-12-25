from harness import *
from so import *
for fr in (0, 100, 256, 400, 512, 700, 1023, 1024, 5000):
    o, _ = run(256, 512, 1024, fr); r = 8192 - 8092 * fr / 1024
    w = 'pageout nu lucrează' if fr >= 1024 else 'swapping' if fr < 256 else 'intensificată' if fr < 512 else ': paginare\n'
    check(w in o and abs(int(o.split()[1].strip(':')) - (0 if fr >= 1024 else r)) <= 0.51, str(fr), o); print(fr, o.strip())
ok('scanrate'); run(code=1); run(300, 200, 1024, 5, code=1); run(0, 0, 0, 0, code=1); ok('erori')
