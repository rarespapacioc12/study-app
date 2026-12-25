// #region solutie
#include <stdio.h>

#define MAX 64

// Intrare: dimensiunea paginii, k = intrări în TLB, apoi adrese logice, până la EOF. Înlocuire FIFO.
int main(void) {
    unsigned long pag, a, tlb[MAX];
    int k, ocupate = 0, urm = 0, hit = 0, miss = 0;
    if (scanf("%lu %d", &pag, &k) != 2 || pag == 0 || k < 1 || k > MAX) { fprintf(stderr, "date greșite\n"); return 1; }
    while (scanf("%lu", &a) == 1) {
        unsigned long p = a / pag;
        int i = 0;
        while (i < ocupate && tlb[i] != p) i++;              // hardware-ul compară toate intrările deodată
        if (i < ocupate) { hit++; printf("%lu: pagina %lu, hit\n", a, p); continue; }
        miss++;
        printf("%lu: pagina %lu, miss\n", a, p);
        tlb[urm] = p;                                        // peste cea mai veche intrare
        urm = (urm + 1) % k;
        if (ocupate < k) ocupate++;
    }
    if (hit + miss == 0) { fprintf(stderr, "nicio adresă\n"); return 1; }
    printf("hit: %d din %d, accesuri la memorie: %d\n", hit, hit + miss, hit + 2 * miss);
    return 0;
}
// #endregion
