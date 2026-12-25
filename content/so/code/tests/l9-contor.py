from harness import *
from so import *
v = [int(re.fullmatch(r'a = (\d+)\n', run()[0])[1]) for _ in range(30)]
check(all(2 <= x <= 2000000 for x in v), 'între 2 și 2000000', v)
ok('valoarea este cel mult 2000000')
def rezultate(k):
    def load(s, l): l['r'] = s['a']
    def store(s, l): s['a'] = l['r'] + 1
    return interleave([[load, store] * k] * 2, {'a': 0}, lambda s: s['a'])
check(rezultate(1) == {1, 2}, 'o incrementare'); 
for k in (2, 3, 4, 5): check(rezultate(k) == set(range(2, 2 * k + 1)), f'k={k}: de la 2 la {2*k}', rezultate(k))
ok('toate intercalările: minimul este 2 pentru cel puțin două incrementări pe thread')
