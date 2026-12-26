from harness import *
m = program()
ok('Stein', 'z^8: True' in m['iesire'])
ok('momente', m['momente'] == [1, 3, 15, 105, 945] and all(m['momente'][k - 1] == F(factorial(2 * k), 2**k * factorial(k)) for k in range(1, 6)))
phi = lambda t: exp(-t * t / 2) / sqrt(2 * pi)
g = [2, -1, .5, 3, -.25]    # un polinom oarecare, numeric
G = lambda t: sum(c * t**k for k, c in enumerate(g)); dG = lambda t: sum(k * c * t**(k - 1) for k, c in enumerate(g) if k)
aproape('Stein, numeric', integ(lambda t: t * G(t) * phi(t), -20, 20), integ(lambda t: dG(t) * phi(t), -20, 20), 1e-6)
ok('(d)', all(m['coada'](a) <= m['margine'](a) for a in (.1, .5, 1, 2, 3, 6)))
aproape('coada 6', integ(lambda t: 1e9 * phi(t), 6, 12), m['coada'](6) * 1e9, 1e-4)
for k, v in ((1, .6827), (2, .9545), (3, .9973)): aproape(f'(a) {k}', integ(phi, -k, k), v, 5e-5)
# (b) aX + b, cu a < 0: P(aX + b <= t) față de integrala densității N(aμ + b, a²σ²)
mu, s, a, b = 1, 2, -3, 5
for t in (-4, 0, 3, 10):
    dens = lambda y: exp(-(y - (a * mu + b))**2 / (2 * a * a * s * s)) / sqrt(2 * pi * a * a * s * s)
    aproape(f'(b) t={t}', 1 - Phi(((t - b) / a - mu) / s), integ(dens, -100, t), 1e-7)
