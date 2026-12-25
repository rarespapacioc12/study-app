from harness import *
o = run()[0]; check(o == 'in memorie: e8 03 00 00\nin mesaj: 00 00 03 e8\ncitit fara conversie: 3892510720\ncitit cu ntohl: 1000\n', '1000', o); ok('1000 în ambele ordini')
