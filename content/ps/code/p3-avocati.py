# #region solutie
from fractions import Fraction as F
from itertools import combinations

p = {1: F(1, 3), 2: F(1, 3), 3: F(1, 6), 4: F(1, 6)}
evenimente = [frozenset(c) for r in range(1, 5) for c in combinations(p, r)]

def P(A):
    return sum((p[w] for w in A), F(0))

def Pcond(A, B):
    return P(A & B) / P(B)

for G in evenimente:
    for T in evenimente:
        if G & T:
            assert (Pcond(G, T) == Pcond(T, G)) == (P(G) == P(T))
        else:                                    # intersecție de probabilitate 0
            assert Pcond(G, T) == Pcond(T, G) == 0
print("verificat pentru toate perechile")

# testul de la curs: raportul celor două probabilități condiționate este P(B) / P(+)
p_b = F(1, 1000)
p_plus = F(98, 100) * p_b + F(1, 100) * (1 - p_b)
raport = p_b / p_plus
p_b_plus = F(98, 100) * raport
print("P(+) =", float(p_plus), " P(B)/P(+) =", raport, " P(B | +) =", p_b_plus, "=", round(float(p_b_plus), 4))
# #endregion
