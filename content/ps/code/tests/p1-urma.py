from harness import *
m = program()
ok('toți B', len(m['F']) == 16 and len(m['rezultate']) == 16 and all(m['rezultate']))
# independent: toate σ-algebrele generate de două mulțimi pe {0,1,2,3}, cu sigma din ps.py
S = [frozenset(c) for r_ in range(5) for c in combinations(range(4), r_)]
bun = True
for X, Y in combinations(S, 2):
    FF = sigma(range(4), X, Y)
    for B in FF:
        G = {A & B for A in FF}
        bun &= sigma(B, *G) == G and G == {A for A in FF if A <= B}
ok('G = σ(G) și G = mulțimile din F incluse în B', bun)
ok('testul respinge o familie greșită', not m['este_sigma_algebra']({frozenset(), frozenset({1})}, frozenset({1, 2})))
