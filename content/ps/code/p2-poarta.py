# #region solutie
from fractions import Fraction as F

ZAR = range(1, 7)

def poarta(i, j):
    return i == j or abs(i - j) == 2

p_a = F(sum(poarta(i, j) for i in ZAR for j in ZAR), 36)
p_cond = {i: F(sum(poarta(i, j) for j in ZAR), 6) for i in ZAR}
cresc = [i for i in ZAR if p_cond[i] > p_a]

print("P(A) =", p_a)
for i in ZAR:
    print(f"P(A | primul zar este {i}) =", p_cond[i])
print("probabilitatea crește pentru i =", cresc)
# #endregion
