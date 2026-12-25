// #region solutie
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

// ./prog octeti     câte pagini ocupă un proces de atâția octeți
int main(int argc, char **argv) {
    long n = argc == 2 ? atol(argv[1]) : 0;
    if (n <= 0) { fprintf(stderr, "utilizare: %s octeti\n", argv[0]); return 1; }
    long pag = getpagesize();                                // la fel: sysconf(_SC_PAGESIZE)
    int x = 0;
    uintptr_t a = (uintptr_t)&x;                             // adresă logică: nu vedem adresa fizică
    printf("pagina: %ld octeți\n", pag);
    printf("%ld octeți: %ld pagini, fragmentare internă %ld\n", n, (n + pag - 1) / pag, (pag - n % pag) % pag);
    printf("&x = %lu: p = %lu, d = %lu\n", (unsigned long)a, (unsigned long)(a / (uintptr_t)pag), (unsigned long)(a % (uintptr_t)pag));
    return 0;
}
// #endregion
