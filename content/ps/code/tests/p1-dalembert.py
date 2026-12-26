from harness import *
m = program()
ok('3/4', m['cel_putin_un_cap'] == F(3, 4) == 1 - F(1, 2) ** 2)
ok('numărul de capete', m['p_capete'] == bin(2, F(1, 2)))
ok('suma', m['p_suma'] == suma(zar, zar) and m['p_suma'][7] == F(1, 6))
