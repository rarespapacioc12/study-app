from harness import *
from so import *
check(run()[0] == 'citire: date\nscriere: SIGSEGV\n', 'protecție')
ok('pagina read-only')
