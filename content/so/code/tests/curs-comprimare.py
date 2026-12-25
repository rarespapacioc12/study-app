from harness import *
from so import *
o, _ = run(3, '7,2,9,21,27,16', '15,3,35,26'); check(o == 'libere: 2 9 21 27 16 15 3 35\nmodificate: 26\ncomprimate: 7\n', 'curs', o); ok('figura din curs')
o, _ = run(2, '5', '8,9'); check(o == 'libere: 8 9\nmodificate:\ncomprimate: 5\n', 'limită', o); ok('un singur cadru liber')
for bad in ([], [3, '1', '2,3'], [1, '', '2'], [1, 'x', '2']): run(*bad, code=1)
ok('erori')
