// #region solutie
#include <stdio.h>
#include <stdlib.h>

struct nod { unsigned long p; long cadru; struct nod *urm; };

// Intrare: M n, apoi n perechi „pagina cadru”, apoi paginile căutate, până la EOF. h(p) = p mod M.
int main(void) {
    unsigned long m, p;
    long f;
    int n, cod = 1;
    if (scanf("%lu %d", &m, &n) != 2 || m < 1 || m > 100000 || n < 0) { fprintf(stderr, "date greșite\n"); return 1; }
    struct nod **t = calloc(m, sizeof *t);
    if (!t) { perror("calloc"); return 1; }
    while (n-- > 0) {
        if (scanf("%lu %ld", &p, &f) != 2) { fprintf(stderr, "date greșite\n"); goto gata; }
        struct nod **q = &t[p % m], *nou = malloc(sizeof *nou);
        if (!nou) { perror("malloc"); goto gata; }
        while (*q) q = &(*q)->urm;                           // la capătul listei
        *nou = (struct nod){ p, f, NULL };
        *q = nou;
    }
    while (scanf("%lu", &p) == 1) {
        int comparari = 0;
        struct nod *q = t[p % m];
        while (q && (comparari++, q->p != p)) q = q->urm;
        printf("pagina %lu: lista %lu, %d comparări -> ", p, p % m, comparari);
        if (q) printf("cadrul %ld\n", q->cadru);
        else printf("trap\n");
    }
    cod = 0;
gata:
    for (unsigned long i = 0; i < m; i++)
        while (t[i]) { struct nod *q = t[i]->urm; free(t[i]); t[i] = q; }
    free(t);
    return cod;
}
// #endregion
