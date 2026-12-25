// #region solutie
#include <stdio.h>

#define MAX 100
struct descriptor { unsigned g, s, baza, limita; } t[MAX];

// Intrare: n, apoi n rânduri „g s baza limita”, apoi perechi „selector deplasament”, până la EOF.
// g, s și n în zecimal, restul în hexa. g = 0: GDT, g = 1: LDT.
int main(void) {
    int n;
    unsigned sel, d;
    if (scanf("%d", &n) != 1 || n < 0 || n > MAX) { fprintf(stderr, "date greșite\n"); return 1; }
    for (int i = 0; i < n; i++)
        if (scanf("%u %u %x %x", &t[i].g, &t[i].s, &t[i].baza, &t[i].limita) != 4) { fprintf(stderr, "date greșite\n"); return 1; }
    while (scanf("%x %x", &sel, &d) == 2) {
        unsigned s = sel >> 3, g = sel >> 2 & 1, p = sel & 3;           // 13 | 1 | 2 biți
        int i = 0;
        printf("s = %u, g = %u, p = %u", s, g, p);
        while (i < n && !(t[i].g == g && t[i].s == s)) i++;
        if (i == n || d >= t[i].limita) { printf(" -> trap\n"); continue; }
        unsigned lin = t[i].baza + d;
        printf(" -> liniar 0x%08X: p1 = %u, p2 = %u, d = 0x%03X\n", lin, lin >> 22, lin >> 12 & 1023, lin & 4095);
    }
    return 0;
}
// #endregion
