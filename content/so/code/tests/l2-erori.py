from harness import *
out, _ = run()
for t in ('inexistent: errno = 2 ', '-1: errno = 9 ', 'adresa 1: errno = 14 ', '99: errno = 22 ', 'imens: errno = 12 ', 'write corect: a reusit'):
    check(t in out, t, out)
import errno
check((errno.EPERM, errno.EIO, errno.EACCES) == (1, 5, 13), 'restul tabelului')
ok('ENOENT 2, EBADF 9, EFAULT 14, EINVAL 22, ENOMEM 12; EPERM 1, EIO 5, EACCES 13')
