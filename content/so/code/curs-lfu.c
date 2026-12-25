// #region solutie
#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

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
    if (argc < 4 || (strcmp(argv[1], "lfu") && strcmp(argv[1], "mfu"))) { fprintf(stderr, "utilizare: %s lfu|mfu <cadre> <pagină>...\n", argv[0]); return 1; }
    int semn = argv[1][0] == 'l' ? 1 : -1;                  // mfu = aceeași căutare, cu ordinea inversată
    int n = numar(argv[2], 1), faults = 0;
    int *cadru = malloc(n * sizeof *cadru), *cont = calloc(n, sizeof *cont), *venit = calloc(n, sizeof *venit);
    if (cadru == NULL || cont == NULL || venit == NULL) { perror("malloc"); return 1; }
    for (int k = 0; k < n; k++) cadru[k] = -1;
    for (int i = 3; i < argc; i++) {
        int p = numar(argv[i], 0), k = 0, fault;
        while (k < n && cadru[k] != p) k++;
        fault = k == n;
        if (fault) {
            for (k = 0; k < n && cadru[k] >= 0; k++) ;      // întâi un cadru liber
            if (k == n) {
                k = 0;
                for (int j = 1; j < n; j++) {
                    int d = semn * (cont[j] - cont[k]);
                    if (d < 0 || (d == 0 && venit[j] < venit[k])) k = j;    // egalitate: FIFO
                }
            }
            cadru[k] = p; cont[k] = 0; venit[k] = i;        // contorul o ia de la capăt la fiecare încărcare
            faults++;
        }
        cont[k]++;
        printf("%d:", p);
        for (k = 0; k < n; k++) if (cadru[k] < 0) printf(" -"); else printf(" %d(%d)", cadru[k], cont[k]);
        puts(fault ? " PF" : "");
    }
    printf("page faults: %d\n", faults);
    free(cadru); free(cont); free(venit);
    return 0;
}
// #endregion
