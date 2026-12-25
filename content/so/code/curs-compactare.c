// #region solutie
#include <stdio.h>
#include <string.h>

// Intrare: blocurile memoriei în ordine, „nume dimensiune”; numele „-” înseamnă gol.
int main(void) {
    char nume[16];
    long dim, vechi = 0, nou = 0, mutat = 0, maxim = 0;      // vechi, nou = adresele de început
    while (scanf("%15s %ld", nume, &dim) == 2) {
        if (!strcmp(nume, "-")) {
            if (dim > maxim) maxim = dim;
        } else {
            printf("%s: baza %ld -> %ld\n", nume, vechi, nou);
            if (vechi != nou) mutat += dim;
            nou += dim;
        }
        vechi += dim;
    }
    if (vechi == 0) { fprintf(stderr, "date greșite\n"); return 1; }
    printf("cel mai mare gol: %ld -> %ld\nmutat: %ld\n", maxim, vechi - nou, mutat);
    return 0;
}
// #endregion
