from harness import *
m = program()
for nume, p in {'două capete': 1/3, 'punct pe rază': 1/2, 'mijloc în disc': 1/4}.items():
    aproape(nume, m['estimari'][nume], p, 4.5 * sqrt(p * (1 - p) / 1_000_000))
# independent: lungimea calculată direct, pe o grilă de puncte
g = (np.arange(200_000) + 0.5) / 200_000
aproape('1: |2 sin(d/2)| > √3', np.mean(np.abs(2 * np.sin(np.pi * g)) > sqrt(3)), 1/3, 1e-4)
aproape('2: 2√(1-r²) > √3', np.mean(2 * np.sqrt(1 - g**2) > sqrt(3)), 1/2, 1e-4)
aproape('3: cu densitatea 2r', np.sum((2 * np.sqrt(1 - g**2) > sqrt(3)) * 2 * g) / 200_000, 1/4, 1e-4)
