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

struct cadru { int pagina, folosit, murdar; };

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "utilizare: %s <cadre> <pagină><r|w>...  (de exemplu 1r 2w)\n", argv[0]); return 1; }
    int n = numar(argv[1], 1), citiri = 0, scrieri = 0;
    struct cadru *c = malloc(n * sizeof *c);
    if (c == NULL) { perror("malloc"); return 1; }
    for (int k = 0; k < n; k++) c[k] = (struct cadru){-1, 0, 0};
    for (int i = 2; i < argc; i++) {
        size_t l = strlen(argv[i]);
        char op = l ? argv[i][l - 1] : 0;
        if (l < 2 || (op != 'r' && op != 'w')) { fprintf(stderr, "acces invalid: %s\n", argv[i]); return 1; }
        argv[i][l - 1] = 0;
        int p = numar(argv[i], 0), k = 0;
        printf("%d%c:", p, op);
        while (k < n && c[k].pagina != p) k++;
        if (k == n) {
            k = 0;                                          // victima LRU; cadrele libere au folosit = 0
            for (int j = 1; j < n; j++) if (c[j].folosit < c[k].folosit) k = j;
            if (c[k].murdar) { printf(" scrie %d,", c[k].pagina); scrieri++; }
            printf(" citește %d", p);
            citiri++;
            c[k].pagina = p; c[k].murdar = 0;
        }
        c[k].folosit = i;
        if (op == 'w') c[k].murdar = 1;
        puts("");
    }
    printf("citiri: %d, scrieri: %d, transferuri: %d\n", citiri, scrieri, citiri + scrieri);
    free(c);
    return 0;
}
// #endregion
