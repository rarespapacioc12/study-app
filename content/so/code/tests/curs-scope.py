from harness import *
out, _ = run(); print(out)
check(out == 'implicit: PTHREAD_SCOPE_SYSTEM\nPTHREAD_SCOPE_PROCESS: Operation not supported\nPTHREAD_SCOPE_SYSTEM: acceptat\n5 fire terminate\n', 'Linux acceptă doar SCS', out)
ok('domeniul de competiție pe Linux')
