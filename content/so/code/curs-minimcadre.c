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

static int pagini(int adresa, int lungime, int dim) {       // câte pagini atinge un bloc
    return (int)(((long long)adresa + lungime - 1) / dim - adresa / dim) + 1;
}

int main(int argc, char **argv) {
    if (argc != 7) { fprintf(stderr, "utilizare: %s <dim. paginii> <adresa instrucțiunii> <lungimea ei> <sursă> <destinație> <lungimea blocului>\n", argv[0]); return 1; }
    int dim = numar(argv[1], 1), li = numar(argv[3], 1), lb = numar(argv[6], 1);
    int a = pagini(numar(argv[2], 0), li, dim), b = pagini(numar(argv[4], 0), lb, dim), c = pagini(numar(argv[5], 0), lb, dim);
    printf("instrucțiune %d, sursă %d, destinație %d, total %d\n", a, b, c, a + b + c);
    return 0;
}
// #endregion
