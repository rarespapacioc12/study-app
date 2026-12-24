from harness import *
from itertools import permutations

def ok(words, alphabet):
    pos = {c: i for i, c in enumerate(alphabet)}
    k = [[pos[c] for c in w] for w in words]
    return all(x <= y for x, y in zip(k, k[1:]))

def verify(words, small):
    """small: literele folosite; forță brută pe permutările lor."""
    inp = f'{len(words)}\n' + '\n'.join(words) + '\n'
    got = run(inp).strip()
    possible = any(ok(words, p) for p in permutations(small))
    if possible: check(sorted(got) == [chr(97 + i) for i in range(26)] and ok(words, got), 'alfabet greșit: ' + got, inp)
    else: check(got == 'Impossible', 'trebuia Impossible', inp)
    return possible

w = ['rivest', 'shamir', 'adleman']; got = run('3\n' + '\n'.join(w) + '\n').strip()
check(len(set(got)) == 26 and ok(w, got), 'exemplu')
check(not verify(['abc', 'ab'], 'abc'), 'prefix')
check(not verify(['a', 'b', 'a'], 'ab'), 'circuit')
print('ok exemplu')
random.seed(1)
yes = 0
for _ in range(300):
    n = random.randint(1, 5)
    words = [''.join(random.choice('abcd') for _ in range(random.randint(1, 4))) for _ in range(n)]
    if random.random() < .5:
        p = random.sample('abcd', 4); words.sort(key=lambda w: [p.index(c) for c in w])
    yes += verify(words, 'abcd')
check(50 < yes < 280, 'cazuri dezechilibrate')
print('ok aleator')
