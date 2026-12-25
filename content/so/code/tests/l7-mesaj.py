from harness import *
for _ in range(50): check(run()[0] == 'Child received: Hello from parent\n', 'mesaj')
ok('mesajul ajunge, de 50 de ori')
