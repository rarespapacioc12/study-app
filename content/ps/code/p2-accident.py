# #region solutie
from math import ceil, log

p = 1 / 500                       # șansa unui accident într-o seară

def cel_putin_unul(zile):
    return 1 - (1 - p) ** zile

an = cel_putin_unul(365)
print(f"într-un an: {an:.4f}")
for zile in (1, 30, 365, 5 * 365):
    print(f"{zile:5} seri: {cel_putin_unul(zile):.4f}")

# după câte seri depășește 1/2?
prag = ceil(log(1 / 2) / log(1 - p))
print("probabilitatea trece de 1/2 după", prag, "seri")
# #endregion
