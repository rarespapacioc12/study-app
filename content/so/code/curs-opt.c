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
    int n = numar(argv[1], 1), m = argc - 2, faults = 0;
    int *cadru = malloc(n * sizeof *cadru), *venit = malloc(n * sizeof *venit), *r = malloc(m * sizeof *r);
    if (cadru == NULL || venit == NULL || r == NULL) { perror("malloc"); return 1; }
    for (int k = 0; k < n; k++) cadru[k] = -1, venit[k] = -1;
    for (int i = 0; i < m; i++) r[i] = numar(argv[i + 2], 0);   // OPT are nevoie de tot șirul dinainte
    for (int i = 0; i < m; i++) {
        int k = 0, fault;
        while (k < n && cadru[k] != r[i]) k++;
        fault = k == n;
        if (fault) {
            int departe = -1;
            for (int j = 0; j < n; j++) {
                int u = i + 1;                              // următoarea folosire a paginii din cadrul j
                if (cadru[j] < 0) u = INT_MAX;              // un cadru liber se ia primul
                else while (u < m && r[u] != cadru[j]) u++; // u == m: nu mai este folosită deloc
                if (u > departe || (u == departe && venit[j] < venit[k])) departe = u, k = j;
                if (cadru[j] < 0) break;
            }
            cadru[k] = r[i]; venit[k] = i;                  // la egalitate a plecat pagina încărcată prima
            faults++;
        }
        printf("%d:", r[i]);
        for (k = 0; k < n; k++) if (cadru[k] < 0) printf(" -"); else printf(" %d", cadru[k]);
        puts(fault ? " PF" : "");
    }
    printf("page faults: %d\n", faults);
    free(cadru); free(venit); free(r);
    return 0;
}
// #endregion
