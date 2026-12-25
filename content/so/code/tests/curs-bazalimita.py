from harness import *
from so import *
o, _ = run(inp='300040 120900\n300040 420939 420940 300039 256000 0')
check(o.split('\n')[:-1] == ['300040 -> permis', '420939 -> permis', '420940 -> trap', '300039 -> trap', '256000 -> trap', '0 -> trap'], 'exemplul din C9:5', o)
o, _ = run(inp='5000 1200\n4999 5000 6199 6200')
check(re.findall(r'-> (\w+)', o) == ['trap', 'permis', 'permis', 'trap'], 'margini', o)
run(inp='', code=1); run(inp='5 x', code=1)
ok('baza <= adresa < baza + limita')
