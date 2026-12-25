from harness import *
from so import *
o, _ = run(3, '0011011'); check(o.endswith('poziția 5: bit 0, victima\nbiți: 0000011\n') and o.count('îl facem 0') == 2, 'figura', o); ok('figura din curs')
o, _ = run(2, '111'); check(o.endswith('poziția 2: bit 0, victima\nbiți: 000\n') and o.count('îl facem 0') == 3, 'toți 1', o); ok('toți biții 1')
for n in range(1, 6):
    for b in product('01', repeat=n):
        for a in range(n):
            o, _ = run(a + 1, ''.join(b)); d = next(d for d in range(n + 1) if b[(a + d) % n] == '0' or d == n); r = list(b)
            for k in range(d): r[(a + k) % n] = '0'
            check(o.endswith(f'poziția {(a + d) % n + 1}: bit 0, victima\nbiți: {"".join(r)}\n'), f'{a} {b}', o)
ok('toate cazurile cu cel mult 5 pagini')
for bad in ([], [4, '011'], [1, '012'], [1, '']): run(*bad, code=1)
ok('erori')
