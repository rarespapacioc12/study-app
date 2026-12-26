from harness import *
m = program()
ok('pierdere', m['pierdere'] == F(1, 200_000))
# independent: suma celor 7 cazuri în care cel puțin un dispozitiv funcționează
v = indep2(bernoulli('1/20'), bernoulli('1/100'), bernoulli('1/100'))
ok('păstrare', Pd(v, lambda t: 0 in t) == m['pastrare'] == F(199_999, 200_000))
