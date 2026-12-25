from harness import *
check(run('zombie')[0] == 'inainte de wait: Z\ndupa wait: -, cod 7\n', 'zombie'); ok('starea Z până la wait')
for _ in range(20):
    m = re.fullmatch(r'orfan: parintele era (\d+), acum este (\d+)\n', run('orfan')[0]); check(m and m[1] != m[2], 'orfan')
run(code=1); ok('orfanul este adoptat')
