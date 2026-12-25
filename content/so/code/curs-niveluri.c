// #region solutie
#include <stdio.h>
#include <stdlib.h>

static int log2i(unsigned long x) { int k = 0; while (x >>= 1) k++; return k; }

// ./prog octeti_pe_intrare d p1 [p2 ...]     câți biți are fiecare câmp
int main(int argc, char **argv) {
    unsigned long e = argc > 3 ? strtoul(argv[1], NULL, 0) : 0;
    int d = argc > 3 ? atoi(argv[2]) : 0, k = log2i(e), total = d;
    if (d < 1 || e != 1UL << k) { fprintf(stderr, "utilizare: %s octeti_pe_intrare d p1 [p2 ...]\n", argv[0]); return 1; }
    for (int i = 3; i < argc; i++) {
        int p = atoi(argv[i]);
        if (p < 1) { fprintf(stderr, "număr de biți greșit: %s\n", argv[i]); return 1; }
        printf("p%d: 2^%d intrări, 2^%d octeți%s\n", i - 2, p, p + k, p + k <= d ? "" : ", nu încape într-o pagină");
        total += p;
    }
    printf("adresa: %d biți, accesuri la memorie: %d\n", total, argc - 3 + 1);
    return 0;
}
// #endregion
