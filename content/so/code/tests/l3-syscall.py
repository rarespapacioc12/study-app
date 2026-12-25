from harness import *
out, _ = run()
check(out == 'Hello!\nacelasi pid: da\napelul 100000: Function not implemented\n', 'ieșirea', out); ok('syscall(2) cu write, getpid și un număr inexistent')
