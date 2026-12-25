// #region solutie
#include <stdio.h>
#include <string.h>

#define MAX 100

static int alege(const char *mod, const long *gol, int n, long cerere) {
    int ales = -1;
    for (int i = 0; i < n; i++) {
        if (gol[i] < cerere) continue;                       // nu încape
        if (!strcmp(mod, "first")) return i;                 // primul bun
        if (ales < 0 || (!strcmp(mod, "best") ? gol[i] < gol[ales] : gol[i] > gol[ales])) ales = i;
    }
    return ales;
}

// ./prog first|best|worst     Intrare: n și cele n goluri, apoi cererile, până la EOF.
int main(int argc, char **argv) {
    long gol[MAX], cerere;
    int n;
    if (argc != 2 || (strcmp(argv[1], "first") && strcmp(argv[1], "best") && strcmp(argv[1], "worst"))) {
        fprintf(stderr, "utilizare: %s first|best|worst\n", argv[0]);
        return 1;
    }
    if (scanf("%d", &n) != 1 || n < 1 || n > MAX) { fprintf(stderr, "date greșite\n"); return 1; }
    for (int i = 0; i < n; i++)
        if (scanf("%ld", &gol[i]) != 1) { fprintf(stderr, "date greșite\n"); return 1; }
    while (scanf("%ld", &cerere) == 1) {
        int i = alege(argv[1], gol, n, cerere);
        if (i >= 0) {
            gol[i] -= cerere;
            printf("%ld -> golul %d, rămân %ld\n", cerere, i + 1, gol[i]);
        } else {
            long total = 0;
            for (int k = 0; k < n; k++) total += gol[k];
            printf("%ld -> așteaptă%s\n", cerere, total >= cerere ? " (fragmentare externă)" : "");
        }
    }
    printf("goluri:");
    for (int i = 0; i < n; i++) printf(" %ld", gol[i]);
    printf("\n");
    return 0;
}
// #endregion
