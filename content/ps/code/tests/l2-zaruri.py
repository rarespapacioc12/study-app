from harness import *
m = program()
ok('răspunsuri', m['raspuns'] == {'roșu': ('verde', F(7, 12)), 'verde': ('negru', F(25, 36)), 'negru': ('roșu', F(7, 12))})
# independent: cu repartiții
R, V, N_ = rep({2: '1/2', 5: '1/2'}), rep({3: '5/6', 6: '1/6'}), rep({1: '1/6', 4: '5/6'})
sup = lambda x, y: Pd(indep2(x, y), lambda t: t[0] > t[1])
ok('perechi', (sup(V, R), sup(N_, V), sup(R, N_)) == (F(7, 12), F(25, 36), F(7, 12)))
v = indep2(R, V, N_)
ok('trei', [Pd(v, lambda t: max(t) == t[i]) for i in range(3)] == [F(5, 12), F(17, 72), F(25, 72)] == list(m['trei'].values()))
for i, z in enumerate(m['trei']): aproape('simulat ' + z, m['sim_trei'][z], m['trei'][z], 0.0025)
