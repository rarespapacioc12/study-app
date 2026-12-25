from harness import *
from so import *
E1 = '''2560
+ SO 400
+ P1 600
+ P2 1000
+ P3 300
. P2
+ P4 700
. P1
+ P5 500
. P4
'''
o, _ = run(inp=E1); L = o.strip().split('\n')
check(L[3] == '+ P3: SO[0,400) P1[400,1000) P2[1000,2000) P3[2000,2300) -[2300,2560)', 'încărcare', o)
check(L[4] == '. P2: SO[0,400) P1[400,1000) -[1000,2000) P3[2000,2300) -[2300,2560)', 'P2 iese', o)
check(L[5] == '+ P4: SO[0,400) P1[400,1000) P4[1000,1700) -[1700,2000) P3[2000,2300) -[2300,2560)', 'P4 intră', o)
check(L[7] == '+ P5: SO[0,400) P5[400,900) -[900,1000) P4[1000,1700) -[1700,2000) P3[2000,2300) -[2300,2560)', 'P5 intră', o)
check(L[8] == '. P4: SO[0,400) P5[400,900) -[900,2000) P3[2000,2300) -[2300,2560)', 'goluri unite', o)
check('nu se poate' in run(inp='100\n+ A 101\n. B\n')[0], 'nu încape')
for _ in range(60):                       # invariant: blocuri lipite, fără goluri vecine
    viu, s = set(), '1000\n'
    for i in range(40):
        if viu and random.random() < .45: x = random.choice(sorted(viu)); viu.discard(x); s += f'. {x}\n'
        else: viu.add(f'P{i}'); s += f'+ P{i} {random.randint(1, 300)}\n'
    for l in run(inp=s)[0].strip().split('\n'):
        b = [(n, int(x), int(y)) for n, x, y in re.findall(r' (\S+)\[(\d+),(\d+)\)', l)]
        check(b[0][1] == 0 and b[-1][2] == 1000 and all(p[2] == q[1] and not p[0] == q[0] == '-' for p, q in zip(b, b[1:])), 'invariant', l)
run(inp='x', code=1); run(inp='100\n+ - 5', code=1)
ok('partiții variabile')
