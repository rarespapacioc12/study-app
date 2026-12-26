from harness import *
m = program()
ok('perechi', len(m['evenimente']) == 15 and 0 < m['creste'] < 225)
# independent: numărare pe 6 rezultate egal probabile
B_ = lambda x: x.bit_count()
ok('numărare', all((B_(a & b) * 6 > B_(a) * B_(b)) == (F(B_(a & b), B_(b)) > F(B_(a), 6)) == (F(B_(a & b), B_(a)) > F(B_(b), 6))
                   for a in range(1, 64) for b in range(1, 64)))
