from harness import *
for k in (1, 5, 40):
    p = start(k); o, _ = p.communicate(timeout=10)
    ids = [tuple(map(int, x)) for x in re.findall(r'pid (\d+) tid (\d+)', o)]
    check(len(ids) == k + 1 and {a for a, _ in ids} == {p.pid}, 'același pid', o)
    check(ids[0][1] == p.pid and len({b for _, b in ids}) == k + 1, 'tid-uri diferite', o)
run(code=1); run(0, code=1)
ok('un thread din program = un task în kernel')
