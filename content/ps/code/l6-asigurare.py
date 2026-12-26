# #region solutie
import numpy as np
import matplotlib.pyplot as plt

MARFA, REZERVA, PRET = 10_000, 3_000, 800
prob = np.array([0.95, 0.05])                       # ajunge / este capturată
fara = np.array([MARFA + REZERVA, REZERVA])         # averea fără asigurare

aritmetica = np.sum(prob * fara)
geometrica = np.exp(np.sum(prob * np.log(fara)))
cu = MARFA + REZERVA - PRET                         # averea cu asigurare, sigură

print(f"cu asigurare: {cu}")
print(f"fără asigurare: media aritmetică {aritmetica:.2f}, media geometrică {geometrica:.2f}")
print(f"preț maxim: după media aritmetică {MARFA + REZERVA - aritmetica:.2f}, "
      f"după cea geometrică {MARFA + REZERVA - geometrica:.2f}")

# simulare: decizia luată de multe ori, independent
np.random.seed(1)
N = 1_000_000
averi = np.where(np.random.random(N) < 0.05, REZERVA, MARFA + REZERVA)
print(f"simulat: aritmetică {averi.mean():.1f}, geometrică {np.exp(np.log(averi).mean()):.1f}")

# cât câștigă, în medie geometrică, asigurarea, în funcție de banii puși deoparte
r = np.linspace(200, 12_000, 500)
avantaj = (MARFA + r - PRET) - (MARFA + r) ** 0.95 * r ** 0.05
plt.plot(r, avantaj)
plt.axhline(0, color="gray")
plt.plot(REZERVA, cu - geometrica, "ro", label="negustorul")
plt.xlabel("rezerva")
plt.ylabel("avantajul asigurării (ruble)")
plt.legend()
plt.show()
# #endregion
