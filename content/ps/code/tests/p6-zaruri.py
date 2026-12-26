from harness import *
m = program()
om = spatiu(ZAR, ZAR)
d = f(lambda t: (t[0], t[0]+t[1]), indep2(zar, zar)); sd = f(lambda t: (t[0]+t[1], t[0]-t[1]), indep2(zar, zar))
ok('rho^2', m['rho2'] == F(1, 2)); aproape('rho', m['rho'], 1/sqrt(2)); aproape('rho ps', rho(d), 1/sqrt(2))
ok('necorelate', m['cov_SD'] == 0 == Cov(sd)); ok('dependente', not sunt_indep(sd))
ok('contraexemplul', m['impreuna'] == 0 and m['produs'] == F(5, 1296) == P(lambda w: sum(w) == 2, om) * P(lambda w: w[0]-w[1] == 1, om))
