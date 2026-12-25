from harness import *
o = run()[0]; p = os.sysconf('SC_PAGESIZE')
check(o == f'len 100, offset 500: Invalid argument\nlen 100, offset 0: ok\nlen 100, offset {p}: ok\nla octetul 500: salut\n', 'offset', o)
ok('offset 500 respins, lungimea 100 acceptată')
