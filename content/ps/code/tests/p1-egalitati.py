from harness import *
m = program()
ok('a, b, d', all(m['diferente'][k] == [] for k in 'abd'))
ok('c diferă doar când x e în A și nu în C', sorted(m['diferente']['c']) == [(True, False, False), (True, True, False)])
S = [frozenset(c) for r_ in range(4) for c in combinations(range(3), r_)]
t3 = list(product(S, repeat=3))
ok('a pe mulțimi', all(A | (B & C) == (A | B) & (A | C) for A, B, C in t3))
ok('b pe mulțimi', all(A & (B & C) == (A & B) & C for A, B, C in t3))
ok('d pe mulțimi', all(A - (B & C) == (A - B) | (A - C) for A, B, C in t3))
ok('c exact când A inclus în C', all(((A | B) & C == A | (B & C)) == (A <= C) for A, B, C in t3))
