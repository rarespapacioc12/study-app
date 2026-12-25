from harness import *
from so import *
o, _ = run(inp='SO 400 A 300 - 100 B 200 - 150 C 250 - 200')
check(o == 'SO: baza 0 -> 0\nA: baza 400 -> 400\nB: baza 800 -> 700\nC: baza 1150 -> 900\ncel mai mare gol: 200 -> 450\nmutat: 450\n', 'exemplu', o)
check('mutat: 0' in run(inp='A 10 - 5')[0], 'nimic de mutat')
run(inp='', code=1)
ok('compactare')
