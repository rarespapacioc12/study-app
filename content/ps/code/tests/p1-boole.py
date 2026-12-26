from harness import *
m = program()
ok('toate șirurile', m['verificate'] == 4096)
ok('exemplu', m['disjuncte']([{1, 2}, {2, 3}, {1, 4}]) == [{1, 2}, {3}, {4}])
# independent: numărare pe măști de biți, șiruri de 4 evenimente pe 3 elemente
ok('numărare', all((a | b | c | d).bit_count() <= a.bit_count() + b.bit_count() + c.bit_count() + d.bit_count()
                   for a, b, c, d in product(range(8), repeat=4)))
