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

struct nod { int pagina; struct nod *sus, *jos; };
static struct nod *varf, *baza;

static void scoate(struct nod *x) {                         // 2 pointeri când x este în interior
    if (x->sus) x->sus->jos = x->jos; else varf = x->jos;
    if (x->jos) x->jos->sus = x->sus; else baza = x->sus;
}
static void pune_in_varf(struct nod *x) {                   // încă 4 pointeri
    x->sus = NULL;
    x->jos = varf;
    if (varf) varf->sus = x; else baza = x;
    varf = x;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "utilizare: %s <cadre> <pagină>...\n", argv[0]); return 1; }
    int n = numar(argv[1], 1), ocupate = 0, faults = 0;
    for (int i = 2; i < argc; i++) {
        int p = numar(argv[i], 0);
        struct nod *x = varf;
        while (x != NULL && x->pagina != p) x = x->jos;     // hardware-ul găsește pagina prin tabela de pagini
        int fault = x == NULL;
        if (fault) {
            faults++;
            if (ocupate < n) {
                x = malloc(sizeof *x);
                if (x == NULL) { perror("malloc"); return 1; }
                ocupate++;
            } else {                                        // victima este la baza stivei, fără căutare
                x = baza;
                scoate(x);
            }
            x->pagina = p;
            pune_in_varf(x);
        } else if (x != varf) {
            scoate(x);
            pune_in_varf(x);
        }
        printf("%d:", p);
        for (x = varf; x != NULL; x = x->jos) printf(" %d", x->pagina);
        puts(fault ? " PF" : "");
    }
    printf("page faults: %d\n", faults);
    while (varf != NULL) { struct nod *x = varf; varf = x->jos; free(x); }
    return 0;
}
// #endregion
