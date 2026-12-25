// #region solutie
#include <stdio.h>
#include <stdlib.h>

static int log2i(unsigned long x) { int k = 0; while (x >>= 1) k++; return k; }

// ./prog m pagina octeti_pe_intrare     adrese pe m biți
int main(int argc, char **argv) {
    int m = argc == 4 ? atoi(argv[1]) : 0;
    unsigned long pag = argc == 4 ? strtoul(argv[2], NULL, 0) : 0, e = argc == 4 ? strtoul(argv[3], NULL, 0) : 0;
    int d = log2i(pag), k = log2i(e);
    if (m < 1 || m > 64 || pag != 1UL << d || e != 1UL << k || d >= m || m - d + k > 63) {
        fprintf(stderr, "utilizare: %s m pagina octeti_pe_intrare (puteri ale lui 2)\n", argv[0]);
        return 1;
    }
    unsigned long intrari = 1UL << (m - d), octeti = intrari * e;
    printf("deplasament: %d biți, număr de pagină: %d biți\n", d, m - d);
    printf("intrări: 2^%d = %lu\n", m - d, intrari);
    printf("tabela: 2^%d = %lu octeți = %lu pagini\n", m - d + k, octeti, (octeti + pag - 1) / pag);
    return 0;
}
// #endregion
