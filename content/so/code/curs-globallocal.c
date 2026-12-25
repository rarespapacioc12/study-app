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

struct cadru { int proces, pagina, folosit; };              // proces: 0 = A, 1 = B, -1 = liber

// LRU; procesul p poate folosi cadrele [de la, până la).
static int acces(struct cadru *c, int de, int pana, int proces, int pagina, int timp) {
    int v = de;
    for (int k = de; k < pana; k++) {
        if (c[k].proces == proces && c[k].pagina == pagina) { c[k].folosit = timp; return 0; }
        if (c[k].folosit < c[v].folosit) v = k;
    }
    c[v] = (struct cadru){proces, pagina, timp};
    return 1;                                               // page fault
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "utilizare: %s <cadre A> <cadre B> <A|B><pagină>...  (de exemplu A1 B1 A2)\n", argv[0]); return 1; }
    int na = numar(argv[1], 1), nb = numar(argv[2], 1), n = na + nb, loc[2] = {0, 0}, glob[2] = {0, 0};
    struct cadru *l = malloc(n * sizeof *l), *g = malloc(n * sizeof *g);
    if (l == NULL || g == NULL) { perror("malloc"); return 1; }
    for (int k = 0; k < n; k++) l[k] = g[k] = (struct cadru){-1, -1, 0};
    for (int i = 3; i < argc; i++) {
        int p = argv[i][0] - 'A';
        if (p != 0 && p != 1) { fprintf(stderr, "acces invalid: %s\n", argv[i]); return 1; }
        int pag = numar(argv[i] + 1, 0);
        loc[p] += p == 0 ? acces(l, 0, na, p, pag, i) : acces(l, na, n, p, pag, i);
        glob[p] += acces(g, 0, n, p, pag, i);
    }
    printf("local:  A %d, B %d, total %d\n", loc[0], loc[1], loc[0] + loc[1]);
    printf("global: A %d, B %d, total %d\n", glob[0], glob[1], glob[0] + glob[1]);
    free(l); free(g);
    return 0;
}
// #endregion
