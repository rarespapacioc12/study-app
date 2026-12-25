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
    if (argc != 4) { fprintf(stderr, "utilizare: %s <intrări TLB> <pagina KB> <working set KB>\n", argv[0]); return 1; }
    long long n = numar(argv[1], 1), pag = numar(argv[2], 1), ws = numar(argv[3], 1);
    printf("TLB reach: %lld KB\n", n * pag);
    printf("intrări necesare: %lld, working set-ul %s\n", (ws + pag - 1) / pag, (ws + pag - 1) / pag <= n ? "încape în TLB" : "nu încape în TLB");
    return 0;
}
// #endregion
