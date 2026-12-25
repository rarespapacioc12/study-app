from harness import *
for _ in range(30):
    o, _ = run(); check(o == 'thread 0: nimic\nthread 1: a primit SIGUSR1\nthread 2: nimic\nthread dedicat: a primit SIGUSR2\n', 'cine primește semnalul', o)
ok('pthread_kill alege thread-ul; sigwait tratează semnalul într-un thread dedicat')
