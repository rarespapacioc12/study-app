// #region solutie
#include <stdio.h>
#include <stdlib.h>

// ./prog adresa_hexa biti...     câmpurile, de la cel mai semnificativ; ultimul este deplasamentul
// IA-32: 10 10 12 sau 10 22     PAE: 2 9 9 12     x86-64: 9 9 9 9 12, 9 9 9 21 sau 9 9 30
int main(int argc, char **argv) {
    int total = 0;
    if (argc < 4) { fprintf(stderr, "utilizare: %s adresa_hexa biti biti...\n", argv[0]); return 1; }
    unsigned long a = strtoul(argv[1], NULL, 16);
    for (int i = 2; i < argc; i++) {
        int b = atoi(argv[i]);
        if (b < 1 || b > 48) { fprintf(stderr, "număr de biți greșit: %s\n", argv[i]); return 1; }
        total += b;
    }
    if (total > 63 || a >> total) { fprintf(stderr, "adresa nu încape pe %d biți\n", total); return 1; }
    for (int i = 2; i < argc; i++) {
        int b = atoi(argv[i]);
        total -= b;                                          // câți biți rămân la dreapta câmpului
        unsigned long v = a >> total & ((1UL << b) - 1);
        if (i < argc - 1) printf("p%d = %lu, ", i - 1, v);
        else printf("d = 0x%lX = %lu\n", v, v);
    }
    return 0;
}
// #endregion
