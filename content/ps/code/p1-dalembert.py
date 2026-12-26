# #region solutie
from collections import Counter
from fractions import Fraction as F
from itertools import product

# (a) spațiul corect: perechi ordonate
aruncari = list(product("CP", repeat=2))
p_capete = {k: F(nr, 4) for k, nr in Counter(w.count("C") for w in aruncari).items()}
cel_putin_un_cap = F(sum("C" in w for w in aruncari), len(aruncari))

# (b) perechi ordonate de zaruri
zaruri = list(product(range(1, 7), repeat=2))
p_suma = {s: F(nr, 36) for s, nr in Counter(map(sum, zaruri)).items()}

print("numărul de capete:", {k: str(v) for k, v in p_capete.items()})
print("P(cel puțin un cap) =", cel_putin_un_cap)
print("P(suma = 7) =", p_suma[7], "; pe {2,...,12} am fi obținut", F(1, 11))
print({s: str(v) for s, v in p_suma.items()})
# #endregion
