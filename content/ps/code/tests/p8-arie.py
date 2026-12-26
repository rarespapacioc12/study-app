from harness import *
m = program()
aproape('E[X^2]', m['aria_medie'], integ(lambda x: x*x, 0, 1)); aproape('1/3', m['aria_medie'], 1/3); aproape('1/2', m['latura_medie'], .5)
np.random.seed(1); u = np.random.random(10**6)
aproape('diferenta = varianta simulata', m['diferenta'], u.var(), .0005); aproape('1/12', m['diferenta'], 1/12)
