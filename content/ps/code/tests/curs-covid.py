from harness import *
m = program()
# independent: 100 000 de oameni, 10 000 bolnavi: 9800 pozitivi, 900 fals pozitivi
ok('prior 0,1', m['tabel'][F(1, 10)][0] == F(9800, 9800 + 900) == F(98, 107))
ok('prior 0,001', m['tabel'][F(1, 1000)] == (F(98, 1097), F(98**2, 98**2 + 999)))
ok('două teste, prior 0,1', m['tabel'][F(1, 10)][1] == bayes(['1/10', '9/10'], [F(98, 100)**2, F(1, 100)**2]) == F(98**2, 98**2 + 9))
