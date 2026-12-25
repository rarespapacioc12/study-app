from harness import *
out, _ = run(); print(out); L = out.splitlines()
check(L[:2] == ['implicit: SCHED_OTHER', 'mostenit: firele au rulat cu SCHED_OTHER'], 'politica din atribut este ignorată', out)
check(L[2] in ('explicit: Operation not permitted', 'explicit: firele au rulat cu SCHED_FIFO'), 'explicit', out)
ok('politica de planificare: moștenită și explicită')
