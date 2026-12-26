from harness import *
m = program()
ok('mesaj', 'verificat' in m['iesire'])
ok('98/1097', m['p_b_plus'] == F(98, 1097) == bayes(['1/1000', '999/1000'], ['98/100', '1/100']))
ok('raportul', m['raport'] == F(100, 1097))
c = lambda x: x.bit_count()
ok('numărare', all((F(c(g & t_), c(t_)) == F(c(g & t_), c(g))) == (c(g) == c(t_) or g & t_ == 0) for g in range(1, 64) for t_ in range(1, 64)))
