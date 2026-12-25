// #region solutie
#include <stdio.h>
#include <stdlib.h>

struct intrare { int valid; unsigned cadru; };

// Adrese pe 32 de biți: p1 (10) | p2 (10) | d (12).
// Intrare: n, apoi n perechi „pagina_virtuala cadru” (zecimal), apoi adrese logice în hexa, până la EOF.
int main(void) {
    static struct intrare *exterioara[1024];                 // toate NULL la început
    unsigned p, f, a;
    int n, interioare = 0;
    if (scanf("%d", &n) != 1 || n < 0) { fprintf(stderr, "date greșite\n"); return 1; }
    while (n-- > 0) {
        if (scanf("%u %u", &p, &f) != 2 || p >> 20 || f >> 20) { fprintf(stderr, "date greșite\n"); return 1; }
        struct intrare **t = &exterioara[p >> 10];
        if (!*t) {                                           // tabela interioară se creează doar la nevoie
            if (!(*t = calloc(1024, sizeof **t))) { perror("calloc"); return 1; }
            interioare++;
        }
        (*t)[p & 1023] = (struct intrare){ 1, f };
    }
    while (scanf("%x", &a) == 1) {
        unsigned p1 = a >> 22, p2 = a >> 12 & 1023, d = a & 4095;
        printf("0x%08X: p1 = %u, p2 = %u, d = 0x%03X -> ", a, p1, p2, d);
        if (!exterioara[p1]) printf("trap (tabela exterioară)\n");
        else if (!exterioara[p1][p2].valid) printf("trap (tabela interioară)\n");
        else printf("cadrul %u -> 0x%08X\n", exterioara[p1][p2].cadru, exterioara[p1][p2].cadru << 12 | d);
    }
    // cu intrări de 4 octeți, fiecare tabelă ocupă exact o pagină
    printf("tabele: 1 + %d, %d octeți\n", interioare, (1 + interioare) * 4096);
    for (int i = 0; i < 1024; i++) free(exterioara[i]);
    return 0;
}
// #endregion
