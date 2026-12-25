from harness import *
for _ in range(20):
    o, _ = run()
    check(o == 'waitpid(lent, WNOHANG) = 0: copilul inca ruleaza\nwait: copilul rapid, cod 1\nwaitpid(lent, 0): copilul lent, cod 2\nnu mai sunt copii\n', 'ordinea apelurilor', o)
ok('wait ia orice copil, waitpid alege și poate să nu blocheze')
