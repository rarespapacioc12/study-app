from harness import *
def f(felie, pasi, *fac):
    v = [0] * len(fac); r = [0] * len(fac); o = []
    for _ in range(pasi): i = v.index(min(v)); o.append(f'T{i + 1}'); v[i] += felie * fac[i]; r[i] += felie
    out, _ = run(felie, pasi, *fac); want = 'ordine: ' + ' '.join(o) + '\n' + ''.join(f'T{i + 1} timp real {a} vruntime {b}\n' for i, (a, b) in enumerate(zip(r, v)))
    check(out == want, f'{felie} {pasi} {fac}', out + want); return out
print(f(10, 7, 1, 2, 4))
f(10, 6, 1, 2); f(5, 9, 1, 1, 1); f(3, 50, 2, 3, 5, 7)
run(code=1); run(10, 5, 0, code=1)
ok('CFS simplificat')
