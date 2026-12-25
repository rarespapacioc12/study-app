from harness import *
from so import *
for n, k in [(2, 1000), (1, 500), (5, 200), (20, 30)] * 6: check(run(n, k)[0] == f'suma = {n * k * (k + 1) // 2}, rămase în buffer = 0\n', 'ieșirea')
ok('broadcast: toate firele termină'); check(run(0, code=1)[1], 'argumente'); ok('argumente invalide')

def fir(k, cere, dupa, toti):
    """synchronized; while (count != cere) wait(); count = dupa; notify()/notifyAll()"""
    def intra(st, l):
        if st['m']: return False
        st['m'] = 1
    def test(st, l): return 4 if st['count'] == cere else None
    def wait(st, l): st['w'].append(k); st['m'] = 0
    def trezit(st, l):
        if k in st['w'] or st['m']: return False
        st['m'] = 1; return 1
    def gata(st, l): st['count'] = dupa; st['w'] = [] if toti else st['w'][1:]; st['m'] = 0
    return [intra, test, wait, trezit, gata]
def tot(n, toti): return interleave([fir(i, 0, 1, toti) for i in range(n)] + [fir(n + i, 1, 0, toti) for i in range(n)], {'m': 0, 'count': 0, 'w': []}, lambda s: s['count'])
check(tot(1, False) == {0} and tot(2, False) == {0, 'deadlock'} and tot(2, True) == {0} and tot(3, True) == {0}, 'notify', (tot(1, False), tot(2, False), tot(2, True)))
ok('toate intercalările: notify() poate bloca 2 producători și 2 consumatori, notifyAll() nu')
