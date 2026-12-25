from harness import *
o, _ = run()
check(o == 'parinte: SIGUSR1 ignorat, SIGUSR2 handler\ndupa fork: SIGUSR1 ignorat, SIGUSR2 handler\ndupa exec: SIGUSR1 ignorat, SIGUSR2 implicita\n', 'acțiunile după fork și exec', o)
ok('fork păstrează tot; exec păstrează doar semnalele ignorate')
