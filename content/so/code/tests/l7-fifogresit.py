from harness import *
for _ in range(20): check(run()[0] == 'Process1 received: Ping from process 1\n', 'propriul mesaj')
ok('cu un singur FIFO în O_RDWR, procesul își citește propriul mesaj')
