// #region solutie
#include <stdio.h>
#include <stdlib.h>

// ./prog pagina proces [octeti_pe_intrare]
int main(int argc, char **argv) {
    long pag = argc > 2 ? atol(argv[1]) : 0, proces = argc > 2 ? atol(argv[2]) : 0;
    long intrare = argc > 3 ? atol(argv[3]) : 4;
    if (pag <= 0 || proces <= 0 || intrare <= 0) {
        fprintf(stderr, "utilizare: %s pagina proces [octeti_pe_intrare]\n", argv[0]);
        return 1;
    }
    long pline = proces / pag, rest = proces % pag, cadre = pline + (rest > 0);
    printf("pagini pline: %ld, rest: %ld\n", pline, rest);
    printf("cadre: %ld, fragmentare internă: %ld\n", cadre, cadre * pag - proces);
    printf("tabela: %ld octeți, fragmentare medie: %ld\n", cadre * intrare, pag / 2);
    return 0;
}
// #endregion
