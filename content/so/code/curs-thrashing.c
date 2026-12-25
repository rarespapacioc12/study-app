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

int main(int argc, char **argv) {
    if (argc != 5) { fprintf(stderr, "utilizare: %s <cadre m> <pagini în localitate> <treceri> <procese maxim>\n", argv[0]); return 1; }
    int m = numar(argv[1], 1), loc = numar(argv[2], 1), treceri = numar(argv[3], 1), kmax = numar(argv[4], 1);
    int *pag = malloc(m * sizeof *pag), *folosit = malloc(m * sizeof *folosit);
    if (pag == NULL || folosit == NULL) { perror("malloc"); return 1; }
    for (int k = 1; k <= kmax; k++) {                       // k = gradul de multiprogramare
        int timp = 0, faults = 0;
        for (int i = 0; i < m; i++) pag[i] = -1, folosit[i] = 0;
        for (int t = 0; t < treceri; t++)
            for (int i = 0; i < loc; i++)
                for (int p = 0; p < k; p++) {               // procesele se execută pe rând, câte o referință
                    int cheie = p * loc + i, f = 0, v = 0;
                    timp++;
                    while (f < m && pag[f] != cheie) f++;
                    if (f == m) {                           // LRU global
                        for (int j = 1; j < m; j++) if (folosit[j] < folosit[v]) v = j;
                        f = v; pag[f] = cheie; faults++;
                    }
                    folosit[f] = timp;
                }
        printf("procese %d, D=%d %s m=%d, page faults %d din %d (%.0f%%)\n", k, k * loc, k * loc > m ? ">" : "<=", m, faults, timp, 100.0 * faults / timp);
    }
    free(pag); free(folosit);
    return 0;
}
// #endregion
