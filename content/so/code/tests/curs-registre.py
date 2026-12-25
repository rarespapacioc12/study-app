from harness import *
out, _ = run()
check(sorted(out.splitlines()) == ['salut din registre', 'write pe descriptorul 99: -9'], 'ieșirea', out); ok('șase parametri în registre; eroarea este -EBADF')
