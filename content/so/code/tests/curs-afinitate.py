from harness import *
out, _ = run(); print(out)
check(out.splitlines()[0] == f'procesoare logice permise: {len(os.sched_getaffinity(0))}', 'număr', out); check('1000' in out, 'fixare', out)
one = min(os.sched_getaffinity(0)); os.sched_setaffinity(0, {one}); check(run()[0].startswith('procesoare logice permise: 1\n'), 'moștenește masca părintelui')
ok('hard affinity')
