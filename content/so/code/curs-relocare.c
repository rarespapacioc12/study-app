// #region solutie
#include <stdio.h>

// Intrare: relocare limita, apoi adrese logice, până la EOF.
int main(void) {
    unsigned long relocare, limita, a;
    if (scanf("%lu %lu", &relocare, &limita) != 2) { fprintf(stderr, "date greșite\n"); return 1; }
    while (scanf("%lu", &a) == 1) {
        if (a < limita) printf("%lu -> %lu\n", a, relocare + a);   // întâi verificarea, apoi adunarea
        else printf("%lu -> trap\n", a);
    }
    return 0;
}
// #endregion
