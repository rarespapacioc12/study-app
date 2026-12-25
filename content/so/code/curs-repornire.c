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

enum { MAX = 256 };

// Copiază n octeți, de la stânga la dreapta. Dacă atinge pagina absentă, se oprește și întoarce 0 (page fault).
static int muta(char *m, int src, int dst, int n, int dim, int absenta) {
    for (int i = 0; i < n; i++) {
        if ((src + i) / dim == absenta || (dst + i) / dim == absenta) return 0;
        m[dst + i] = m[src + i];
    }
    return 1;
}

// Varianta sigură: atinge toate paginile blocului, fără să modifice nimic. 0 = page fault.
static int atinge(int start, int n, int dim, int absenta) {
    for (int i = 0; i < n; i++) if ((start + i) / dim == absenta) return 0;
    return 1;
}

int main(int argc, char **argv) {
    if (argc != 7) { fprintf(stderr, "utilizare: %s <memorie> <sursă> <destinație> <n> <dim. paginii> <pagina absentă>\n", argv[0]); return 1; }
    int src = numar(argv[2], 0), dst = numar(argv[3], 0), n = numar(argv[4], 1), dim = numar(argv[5], 1), abs_ = numar(argv[6], 0);
    int len = (int)strlen(argv[1]);
    if (len >= MAX || src >= len || dst >= len || n > len - src || n > len - dst) { fprintf(stderr, "blocurile ies din memorie\n"); return 1; }
    char corect[MAX], naiv[MAX], sigur[MAX];
    strcpy(corect, argv[1]); strcpy(naiv, argv[1]); strcpy(sigur, argv[1]);

    muta(corect, src, dst, n, dim, -1);         // toate paginile sunt în memorie

    if (!muta(naiv, src, dst, n, dim, abs_)) {  // page fault la mijloc
        printf("la page fault:  %s\n", naiv);
        muta(naiv, src, dst, n, dim, -1);       // pagina a fost adusă; instrucțiunea o ia de la capăt
    }

    if (!atinge(src, n, dim, abs_) || !atinge(dst, n, dim, abs_))
        printf("cu verificare:  %s  (page fault înainte de prima scriere)\n", sigur);
    muta(sigur, src, dst, n, dim, -1);          // acum toate paginile sunt în memorie

    printf("corect:         %s\n", corect);
    printf("repornire:      %s%s\n", naiv, strcmp(naiv, corect) ? "  GREȘIT" : "");
    printf("cu verificare:  %s\n", sigur);
    return 0;
}
// #endregion
