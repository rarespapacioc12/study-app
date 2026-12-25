// #region solutie
#include <stdio.h>

#define MAX 1000

// Intrare: k, lista celor k cadre libere, apoi N = numărul de pagini ale procesului.
int main(void) {
    int k, n, liber[MAX];
    if (scanf("%d", &k) != 1 || k < 0 || k > MAX) { fprintf(stderr, "date greșite\n"); return 1; }
    for (int i = 0; i < k; i++)
        if (scanf("%d", &liber[i]) != 1) { fprintf(stderr, "date greșite\n"); return 1; }
    if (scanf("%d", &n) != 1 || n < 1) { fprintf(stderr, "date greșite\n"); return 1; }
    if (n > k) { printf("nu încape: %d pagini, %d cadre libere\n", n, k); return 0; }
    for (int p = 0; p < n; p++) printf("pagina %d -> cadrul %d\n", p, liber[p]);
    printf("libere:");
    for (int i = n; i < k; i++) printf(" %d", liber[i]);
    printf("\n");
    return 0;
}
// #endregion
