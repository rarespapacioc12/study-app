from harness import *
from so import *
check(run(4, 12, 10, 10)[0] == 'p1: 2^10 intrări, 2^12 octeți\np2: 2^10 intrări, 2^12 octeți\nadresa: 32 biți, accesuri la memorie: 3\n', 'C9:41')
N = ', nu încape într-o pagină'
check(run(4, 12, 42, 10)[0].startswith(f'p1: 2^42 intrări, 2^44 octeți{N}\n'), 'C9:43')
check(run(4, 12, 32, 10, 10)[0] == f'p1: 2^32 intrări, 2^34 octeți{N}\np2: 2^10 intrări, 2^12 octeți\np3: 2^10 intrări, 2^12 octeți\nadresa: 64 biți, accesuri la memorie: 4\n', 'C9:44')
o = run(8, 12, 9, 9, 9, 9)[0]; check('nu încape' not in o and 'adresa: 48 biți, accesuri la memorie: 5' in o, 'C9:65')
o = run(8, 13, 3, 10, 10)[0]; check('nu încape' not in o and o.startswith('p1: 2^3 intrări, 2^6 octeți') and 'adresa: 36 biți, accesuri la memorie: 4' in o, '36 de biți')
run(code=1); run(4, 12, 0, code=1)
ok('dimensiuni pe niveluri')
