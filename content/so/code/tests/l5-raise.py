from harness import *
o, _ = run()
check(o == 'dupa raise: 1\ndupa kill(getpid(), ...): 2\n', 'fiecare apel declanșează handler-ul o dată', o)
ok('raise și kill(getpid()) au același efect')
