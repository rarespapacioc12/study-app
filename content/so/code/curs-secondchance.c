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
    if (argc < 3) { fprintf(stderr, "utilizare: %s <cadre> <pagină>...\n", argv[0]); return 1; }
    int n = numar(argv[1], 1), ac = 0, faults = 0;
    int *cadru = malloc(n * sizeof *cadru), *bit = calloc(n, sizeof *bit);
    if (cadru == NULL || bit == NULL) { perror("malloc"); return 1; }
    for (int k = 0; k < n; k++) cadru[k] = -1;
    for (int i = 2; i < argc; i++) {
        int p = numar(argv[i], 0), k = 0, fault;
        while (k < n && cadru[k] != p) k++;
        fault = k == n;
        if (fault) {
            while (bit[ac] == 1) {                          // a doua șansă: ștergem bitul și trecem mai departe
                bit[ac] = 0;
                ac = (ac + 1) % n;
            }
            cadru[ac] = p; bit[ac] = 1;
            ac = (ac + 1) % n;
            faults++;
        } else bit[k] = 1;                                  // acul nu se mișcă la hit
        printf("%d:", p);
        for (k = 0; k < n; k++) if (cadru[k] < 0) printf(" -"); else printf(" %d/%d", cadru[k], bit[k]);
        printf(" ac=%d%s\n", ac + 1, fault ? " PF" : "");
    }
    printf("page faults: %d\n", faults);
    free(cadru); free(bit);
    return 0;
}
// #endregion
