from harness import *
m = program()
# independent: din 10000 de coduri: 7500 cu bug (375 acceptate), 2500 fără (2450 acceptate)
ex = [F(375, 2825), F(2450, 2825), F(7125, 7175), F(50, 7175)]
ok('exact', list(m['exact'].values()) == ex == [F(15, 113), F(98, 113), F(285, 287), F(2, 287)])
n = [28_250, 28_250, 71_750, 71_750]
for (k, s), p, nn in zip(m['simulat'].items(), ex, n): aproape(k, s, p, 5 * sqrt(float(p * (1 - p)) / nn))
