// #region solutie
#include <stdio.h>

// Intrare: baza limita, apoi adresele emise de CPU, până la EOF.
int main(void) {
    unsigned long baza, limita, a;
    if (scanf("%lu %lu", &baza, &limita) != 2) { fprintf(stderr, "date greșite\n"); return 1; }
    while (scanf("%lu", &a) == 1) {
        if (a >= baza && a < baza + limita) printf("%lu -> permis\n", a);
        else printf("%lu -> trap\n", a);
    }
    return 0;
}
// #endregion
