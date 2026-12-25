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

enum politica { FIFO, LRU, OPT, CEAS };

// Numărul de page fault-uri pentru șirul r, cu n cadre.
static int simuleaza(enum politica pol, int n, const int *r, int m) {
    int faults = 0, ac = 0;
    int *cadru = malloc(n * sizeof *cadru), *cheie = calloc(n, sizeof *cheie), *bit = calloc(n, sizeof *bit);
    if (cadru == NULL || cheie == NULL || bit == NULL) { perror("malloc"); exit(1); }
    for (int k = 0; k < n; k++) cadru[k] = -1;
    for (int i = 0; i < m; i++) {
        int k = 0;
        while (k < n && cadru[k] != r[i]) k++;
        if (k < n) {                                        // hit
            if (pol == LRU) cheie[k] = i + 1;
            bit[k] = 1;
            continue;
        }
        faults++;
        if (pol == CEAS) {
            while (bit[ac]) { bit[ac] = 0; ac = (ac + 1) % n; }
            k = ac; ac = (ac + 1) % n;
        } else {
            k = 0;
            if (pol == OPT) for (int j = 0; j < n; j++) {   // cheia mai mică = folosită mai târziu
                int u = i + 1;
                while (u < m && r[u] != cadru[j]) u++;
                cheie[j] = cadru[j] < 0 ? INT_MIN : -u;
            }
            for (int j = 1; j < n; j++) if (cheie[j] < cheie[k]) k = j;
        }
        cadru[k] = r[i]; cheie[k] = i + 1; bit[k] = 1;
    }
    free(cadru); free(cheie); free(bit);
    return faults;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "utilizare: %s <cadre maxim> <pagină>...\n", argv[0]); return 1; }
    int max = numar(argv[1], 1), m = argc - 2, inainte = INT_MAX;
    int *r = malloc(m * sizeof *r);
    if (r == NULL) { perror("malloc"); return 1; }
    for (int i = 0; i < m; i++) r[i] = numar(argv[i + 2], 0);
    puts("cadre FIFO LRU OPT second-chance");
    for (int n = 1; n <= max; n++) {
        int f = simuleaza(FIFO, n, r, m);
        printf("%d %d %d %d %d%s\n", n, f, simuleaza(LRU, n, r, m), simuleaza(OPT, n, r, m), simuleaza(CEAS, n, r, m),
               f > inainte ? "  anomalia lui Belady la FIFO" : "");
        inainte = f;
    }
    free(r);
    return 0;
}
// #endregion
