from harness import *
m = program()
ok('valori', m['sub_5'] == m['peste_10'] == F(1, 3))
aproape('sim', m['sim_5'], 1/3, .002); aproape('sim', m['sim_10'], 1/3, .002)
# așteptarea este uniformă pe [0, 15): verificare pe o grilă fină
g = [((-k) % 15000) / 1000 for k in range(1, 30000)]
aproape('grila < 5', sum(w < 5 for w in g) / len(g), 1/3, 1e-3); aproape('grila > 10', sum(w > 10 for w in g) / len(g), 1/3, 1e-3)
