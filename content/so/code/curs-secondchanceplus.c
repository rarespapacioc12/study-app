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
    if (argc < 3) { fprintf(stderr, "utilizare: %s <poziția acului, de la 1> <referință,modificare>...  (de exemplu 10 01 00)\n", argv[0]); return 1; }
    int ac = numar(argv[1], 1) - 1, n = argc - 2;
    char **b = argv + 2;                                    // b[i][0] = bitul de referință, b[i][1] = bitul de modificare
    if (ac >= n) { fprintf(stderr, "acul este în afara cozii\n"); return 1; }
    for (int i = 0; i < n; i++)
        if (strlen(b[i]) != 2 || strspn(b[i], "01") != 2) { fprintf(stderr, "pereche invalidă: %s\n", b[i]); return 1; }

    for (int tur = 1; ; tur++) {                            // cel mult 4 tururi
        const char *cautat = tur % 2 ? "00" : "01";         // turele impare: (0,0); turele pare: (0,1)
        for (int pas = 0; pas < n; pas++, ac = (ac + 1) % n) {
            if (strcmp(b[ac], cautat) == 0) {
                printf("victima: poziția %d, turul %d, %s\n", ac + 1, tur, b[ac][1] == '1' ? "se scrie pe disc" : "fără scriere");
                printf("biți:");
                for (int i = 0; i < n; i++) printf(" %s", b[i]);
                puts("");
                return 0;
            }
            if (tur % 2 == 0) b[ac][0] = '0';               // turele pare șterg bitul de referință
        }
    }
}
// #endregion
