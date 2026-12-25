// #region solutie
#include <stdio.h>
#include <stdlib.h>

static void biti(unsigned long x, int k) {                   // ultimii k biți ai lui x
    for (int i = k - 1; i >= 0; i--) putchar('0' + (int)(x >> i & 1));
}

// ./prog m n adresa...     adrese pe m biți, pagini de 2^n octeți
int main(int argc, char **argv) {
    int m = argc > 3 ? atoi(argv[1]) : 0, n = argc > 3 ? atoi(argv[2]) : 0;
    if (n < 1 || m <= n || m > 48) { fprintf(stderr, "utilizare: %s m n adresa...\n", argv[0]); return 1; }
    for (int i = 3; i < argc; i++) {
        unsigned long a = strtoul(argv[i], NULL, 0);         // merge și cu 0x...
        if (a >> m) { printf("%s: nu încape pe %d biți\n", argv[i], m); continue; }
        printf("%s = ", argv[i]);
        biti(a >> n, m - n);
        putchar('|');
        biti(a, n);
        printf(": p = %lu, d = %lu\n", a >> n, a & ((1UL << n) - 1));
    }
    return 0;
}
// #endregion
