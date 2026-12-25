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

static int lru(int n, const int *r, int m) {                // page fault-uri LRU cu n cadre
    int faults = 0, *cadru = malloc(n * sizeof *cadru), *folosit = calloc(n, sizeof *folosit);
    if (cadru == NULL || folosit == NULL) { perror("malloc"); exit(1); }
    for (int k = 0; k < n; k++) cadru[k] = -1;
    for (int i = 0; i < m; i++) {
        int k = 0, v = 0;
        while (k < n && cadru[k] != r[i]) k++;
        if (k == n) {
            for (int j = 1; j < n; j++) if (folosit[j] < folosit[v]) v = j;
            k = v; cadru[k] = r[i]; faults++;
        }
        folosit[k] = i + 1;
    }
    free(cadru); free(folosit);
    return faults;
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "utilizare: %s <limita de jos %%> <limita de sus %%> <cadre maxim> <pagină>...\n", argv[0]); return 1; }
    int jos = numar(argv[1], 0), sus = numar(argv[2], jos), max = numar(argv[3], 1), m = argc - 4;
    int *r = malloc(m * sizeof *r);
    if (r == NULL) { perror("malloc"); return 1; }
    for (int i = 0; i < m; i++) r[i] = numar(argv[i + 4], 0);
    for (int n = 1; n <= max; n++) {
        int f = lru(n, r, m);
        double rata = 100.0 * f / m;
        printf("%d cadre: %d page faults, %.1f%%, %s\n", n, f, rata, rata > sus ? "primește un cadru" : rata < jos ? "pierde un cadru" : "rămâne așa");
    }
    free(r);
    return 0;
}
// #endregion
