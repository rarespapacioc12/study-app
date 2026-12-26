from harness import *
m = program()
ok('toate perechile', len(m['diferente']) == 256 and min(m['diferente'].values()) == 0)
ok('mesaj', 'Ω: True' in m['iesire'])
# independent: probabilitate de numărare, evenimente ca măști de biți; diferența este P((A∪B)^c)
c = lambda x: bin_(x)
def bin_(x): return x.bit_count()
ok('identitatea', all(bin_(a & b) - (bin_(a) + bin_(b) - 6) == 6 - bin_(a | b) >= 0 for a in range(64) for b in range(64)))
