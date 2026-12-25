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
    if (argc < 5) { fprintf(stderr, "utilizare: %s <biți de adresă> <octeți pe intrare> <mărimea procesului> <mărimea paginii>...\n", argv[0]); return 1; }
    int biti = numar(argv[1], 1), intrare = numar(argv[2], 1), proces = numar(argv[3], 1);
    if (biti > 48) { fprintf(stderr, "cel mult 48 de biți\n"); return 1; }
    for (int i = 4; i < argc; i++) {
        long long pag = numar(argv[i], 1);
        if ((pag & (pag - 1)) != 0 || pag > 1LL << biti) { fprintf(stderr, "mărime de pagină invalidă: %s\n", argv[i]); return 1; }
        long long intrari = (1LL << biti) / pag, pagini = (proces + pag - 1) / pag;
        printf("pagina %lld: tabela %lld intrări, %lld octeți; procesul %lld pagini, fragmentare internă %lld octeți\n",
               pag, intrari, intrari * intrare, pagini, pagini * pag - proces);
    }
    return 0;
}
// #endregion
