from harness import *
o = run()[0]; check(o == 'counter = 4 in 9 ordini\ncounter = 5 in 2 ordini\ncounter = 6 in 9 ordini\n', 'intercalări', o); ok('4, 5 sau 6')
