// #region solutie
#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>

static int numar(const char *s, int min) {      // întreg valid, cel puțin min
    char *e;
    errno = 0;
    long v = strtol(s, &e, 10);
    if (*s == 0 || *e != 0 || errno != 0 || v < min || v > INT_MAX) {
        fprintf(stderr, "argument invalid: %s\n", s);
        exit(1);
    }
    return (int)v;
}

enum { PAGINI = 8, DIM = 4096 };

int main(int argc, char **argv) {
    // tabela de pagini din figură: 0 -> 4, 2 -> 6, 5 -> 9; -1 = bitul i
    int cadru[PAGINI] = {4, -1, 6, -1, -1, 9, -1, -1};
    int libere[] = {7, 8, 10}, nlibere = 3, urm = 0;
    if (argc < 2) { fprintf(stderr, "utilizare: %s <adresă logică>...\n", argv[0]); return 1; }
    for (int i = 1; i < argc; i++) {
        int a = numar(argv[i], 0), p = a / DIM, d = a % DIM;
        if (p >= PAGINI) { fprintf(stderr, "%d: referință invalidă, procesul este oprit\n", a); return 1; }
        int fault = cadru[p] < 0;
        if (fault) {                            // pagină validă, dar absentă: o aducem într-un cadru liber
            if (urm == nlibere) { fprintf(stderr, "%d: nu mai există cadru liber\n", a); return 1; }
            cadru[p] = libere[urm++];
        }
        printf("%d: pagina %d, deplasament %d, cadrul %d, adresa fizică %d%s\n", a, p, d, cadru[p], cadru[p] * DIM + d, fault ? ", page fault" : "");
    }
    return 0;
}
// #endregion
