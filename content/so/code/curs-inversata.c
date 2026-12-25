// #region solutie
#include <stdio.h>

#define MAX 1024

// Intrare: dimensiunea paginii, n = cadre, pentru fiecare cadru „pid pagina” (-1 -1 = liber),
// apoi referințe „pid adresa”, până la EOF.
int main(void) {
    long pag, pid[MAX], p[MAX], cine, a;
    int n;
    if (scanf("%ld %d", &pag, &n) != 2 || pag < 1 || n < 1 || n > MAX) { fprintf(stderr, "date greșite\n"); return 1; }
    for (int i = 0; i < n; i++)
        if (scanf("%ld %ld", &pid[i], &p[i]) != 2) { fprintf(stderr, "date greșite\n"); return 1; }
    while (scanf("%ld %ld", &cine, &a) == 2) {
        int i = 0;
        while (i < n && !(pid[i] == cine && p[i] == a / pag)) i++;      // căutare liniară
        printf("(%ld, %ld, %ld) -> ", cine, a / pag, a % pag);
        if (i < n) printf("i = %d, %d comparări, adresa %ld\n", i, i + 1, i * pag + a % pag);
        else printf("trap după %d comparări\n", n);
    }
    return 0;
}
// #endregion
