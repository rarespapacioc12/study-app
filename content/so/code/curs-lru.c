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
    int n = numar(argv[1], 1), faults = 0, ceas = 0;
    int *cadru = malloc(n * sizeof *cadru), *contor = malloc(n * sizeof *contor);
    if (cadru == NULL || contor == NULL) { perror("malloc"); return 1; }
    for (int k = 0; k < n; k++) cadru[k] = -1, contor[k] = 0;
    for (int i = 2; i < argc; i++) {
        int p = numar(argv[i], 0), k = 0, fault;
        ceas++;                                             // ceasul logic: un tact la fiecare referință
        while (k < n && cadru[k] != p) k++;
        fault = k == n;
        if (fault) {
            k = 0;                                          // victima: contorul cel mai mic; cadrele libere au 0
            for (int j = 1; j < n; j++) if (contor[j] < contor[k]) k = j;
            cadru[k] = p;
            faults++;
        }
        contor[k] = ceas;                                   // momentul ultimei folosiri
        printf("%d:", p);
        for (k = 0; k < n; k++) if (cadru[k] < 0) printf(" -"); else printf(" %d", cadru[k]);
        puts(fault ? " PF" : "");
    }
    printf("page faults: %d\n", faults);
    free(cadru); free(contor);
    return 0;
}
// #endregion
