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
    if (argc != 3) { fprintf(stderr, "utilizare: %s <poziția acului, de la 1> <biți, de exemplu 0011011>\n", argv[0]); return 1; }
    int ac = numar(argv[1], 1) - 1, n = (int)strlen(argv[2]);
    char *bit = argv[2];                                    // argv poate fi modificat
    if (n == 0 || ac >= n || strspn(bit, "01") != (size_t)n) { fprintf(stderr, "date invalide\n"); return 1; }
    while (bit[ac] == '1') {
        printf("poziția %d: bit 1, îl facem 0\n", ac + 1);
        bit[ac] = '0';
        ac = (ac + 1) % n;
    }
    printf("poziția %d: bit 0, victima\n", ac + 1);
    printf("biți: %s\n", bit);
    return 0;
}
// #endregion
