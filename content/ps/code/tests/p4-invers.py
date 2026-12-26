from harness import *
m = program()
ok('valorile', m['media_inversului'] == F(49, 120) and m['inversul_mediei'] == F(2, 7))
ok('prin repartitia lui 1/X', E(f(lambda x: F(1, x), zar)) == m['media_inversului'] and 1 / E(zar) == m['inversul_mediei'])
