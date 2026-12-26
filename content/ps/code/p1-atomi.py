# #region solutie
from itertools import combinations

OMEGA = {1, 2, 3, 4, 5, 6}
A, B = {1, 2}, {2, 3}

# doi ω sunt în același atom dacă nici A, nici B nu îi deosebesc
atomi = {}
for w in OMEGA:
    atomi.setdefault((w in A, w in B), set()).add(w)
atomi = list(atomi.values())

# σ(A, B) = toate reuniunile de atomi
sigma_ab = [set().union(*alesi) for r in range(len(atomi) + 1) for alesi in combinations(atomi, r)]

print("atomi:", atomi)
print("număr de elemente:", len(sigma_ab))
for multime in sigma_ab:
    print(sorted(multime))
# #endregion
