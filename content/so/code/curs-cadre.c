// #region solutie
#include <stdio.h>

#define MAX 1024

// Intrare: câte un rând pe proces: n, apoi cele n cadre din tabela lui de pagini; până la EOF.
int main(void) {
    int folosit[MAX] = {0}, n, f, pagini = 0, cadre = 0;
    while (scanf("%d", &n) == 1)
        while (n-- > 0) {
            if (scanf("%d", &f) != 1 || f < 0 || f >= MAX) { fprintf(stderr, "date greșite\n"); return 1; }
            pagini++;
            if (!folosit[f]++) cadre++;                      // cadrul se numără o singură dată
        }
    printf("pagini: %d, cadre: %d, economie: %d\n", pagini, cadre, pagini - cadre);
    return 0;
}
// #endregion
