// #region solutie
#include <stdio.h>

#define MAX 1024

// Intrare: dimensiunea paginii, n, cele n cadre (-1 = invalid), apoi adrese logice, până la EOF.
int main(void) {
    unsigned long pag, a;
    long cadru[MAX];
    int n, biti = 0;
    if (scanf("%lu %d", &pag, &n) != 2 || pag < 2 || (pag & (pag - 1)) || n < 1 || n > MAX) {
        fprintf(stderr, "date greșite\n");                   // pagina trebuie să fie putere a lui 2
        return 1;
    }
    for (int i = 0; i < n; i++)
        if (scanf("%ld", &cadru[i]) != 1) { fprintf(stderr, "date greșite\n"); return 1; }
    while (1UL << biti < pag) biti++;
    while (scanf("%lu", &a) == 1) {
        unsigned long p = a >> biti, d = a & (pag - 1);      // a / pag, a % pag
        printf("%lu: p = %lu, d = %lu", a, p, d);
        if (p >= (unsigned long)n || cadru[p] < 0) printf(" -> trap\n");
        else printf(", cadrul %ld -> %lu\n", cadru[p], ((unsigned long)cadru[p] << biti) | d);
    }
    return 0;
}
// #endregion
