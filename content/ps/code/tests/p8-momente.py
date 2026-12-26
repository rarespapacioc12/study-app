from harness import *
m = program()
for l in (.5, 1, 3):
    v = {m['lam']: l}; q = lambda x: l*exp(-l*x)
    aproape(f'media {l}', m['media'].subs(v), integ(lambda x: x*q(x), 0, inf), 1e-7)
    aproape(f'moment {l}', m['moment2'].subs(v), integ(lambda x: x*x*q(x), 0, inf), 1e-7)
    aproape(f'varianta {l}', m['varianta'].subs(v), 1/l**2)
