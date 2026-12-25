// #region solutie
#include <errno.h>
#include <stdio.h>
#include <stdlib.h>

// Machetă a interfeței de apeluri: tabelă indexată după număr, cod de eroare separat de rezultat.
typedef int functie(const long *arg, long *retval);

static int sys_aduna(const long *arg, long *retval)
{
    *retval = arg[0] + arg[1];
    return 0;                             // 0 = fără eroare, nu rezultatul
}

static int sys_imparte(const long *arg, long *retval)
{
    if (arg[1] == 0) return EINVAL;       // codul de eroare; *retval nu contează
    *retval = arg[0] / arg[1];
    return 0;
}

static functie *const tabela[] = { sys_aduna, sys_imparte };

// Ce vede programul: rezultatul sau -1, cu errno setat.
static long apel(long nr, long a, long b)
{
    long arg[2] = { a, b }, retval = 0;
    int eroare = ENOSYS;
    if (nr >= 0 && nr < (long)(sizeof tabela / sizeof tabela[0])) eroare = tabela[nr](arg, &retval);
    if (eroare != 0) { errno = eroare; return -1; }
    return retval;
}

int main(int argc, char *argv[])
{
    if (argc != 4) { fprintf(stderr, "utilizare: %s <numar> <a> <b>\n", argv[0]); return 1; }
    errno = 0;
    long r = apel(atol(argv[1]), atol(argv[2]), atol(argv[3]));
    if (r == -1 && errno != 0) { perror("apel"); return 1; }   // -1 poate fi și rezultat corect
    printf("%ld\n", r);
    return 0;
}
// #endregion
