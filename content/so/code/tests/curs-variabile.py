from harness import *
o = run()[0]; m = re.fullmatch(r'copil:   20 20 20 adresa (\S+)\nparinte: 5 5 5 adresa (\S+)\n', o)
check(m and m[1] == m[2], 'valori', o); ok('20 în copil, 5 în părinte, aceeași adresă virtuală')
