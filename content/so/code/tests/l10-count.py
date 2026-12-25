from harness import *
from so import *

def verifica(out, cereri, MAX=5):
    L = out.splitlines(); check(L[0] == f'MAX_RESOURCES={MAX}', 'antetul', out)
    liber, luate, date = MAX, [], []
    for l in L[1:]:
        m = re.fullmatch(r'(Got|Released) (\d+) resources (\d+) remaining', l); check(m, 'formatul', l)
        c, r = int(m[2]), int(m[3])
        liber += -c if m[1] == 'Got' else c; (luate if m[1] == 'Got' else date).append(c)
        check(r == liber and 0 <= liber <= MAX, 'numărul de resurse rămase', out)
    check(sorted(luate) == sorted(date) == sorted(cereri) and liber == MAX, 'tot ce s-a luat s-a dat înapoi', out)
for _ in range(100): verifica(run()[0], [2, 2, 1, 3, 2])
ok('exemplul din laborator, de 100 de ori')
for _ in range(60):
    c = [random.randint(1, 5) for _ in range(random.randint(1, 25))]; verifica(run(*c)[0], c)
ok('cereri întâmplătoare')
for a in (['6'], ['0'], ['2', '-1'], ['abc']): check('între 1 și 5' in run(*a, code=1)[1], 'cerere invalidă', a)
ok('cereri invalide')

# Fără mutex: test, citire, scriere. Două fire cer câte 3 din 5.
def fara():
    def test(st, l): return None if st['r'] >= 3 else 4
    def cit(st, l): l['x'] = st['r']
    def scr(st, l): st['r'] = l['x'] - 3
    def luat(st, l): st['luate'] += 3
    return [test, cit, scr, luat]
R = interleave([fara(), fara()], {'r': 5, 'luate': 0}, lambda s: (s['r'], s['luate']))
check((2, 6) in R and (-1, 6) in R and (2, 3) in R, 'race condition', R)
def cu():
    def lock(st, l):
        if st['m']: return False
        st['m'] = 1
    def unlock(st, l): st['m'] = 0
    test, cit, scr, luat = fara()
    return [lock, lambda st, l: None if st['r'] >= 3 else 5, cit, scr, luat, unlock]
check(interleave([cu(), cu()], {'r': 5, 'luate': 0, 'm': 0}, lambda s: (s['r'], s['luate'])) == {(2, 3)}, 'cu mutex')
ok('toate intercalările: fără mutex se pot da 6 resurse din 5, cu mutex niciodată')
