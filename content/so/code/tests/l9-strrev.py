from harness import *
check(run('hello')[0] == 'olleh\n', 'exemplul din laborator')
for s in ('', 'a', 'ab', 'doua cuvinte', 'x' * 5000 + 'y'): check(run(s)[0] == s[::-1] + '\n', 'invers', s)
check('utilizare' in run(code=1)[1], 'fără argument'); run('a', 'b', code=1)
ok('strrev')
