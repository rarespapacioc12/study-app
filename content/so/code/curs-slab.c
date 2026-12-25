// #region solutie
#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>

static int numar(const char *s, int min) {      // întreg valid, cel puțin min
    char *e;
    errno = 0;
    long v = strtol(s, &e, 10);
    if (*s == 0 || *e != 0 || errno != 0 || v < min || v > INT_MAX) {
        fprintf(stderr, "argument invalid: %s\n", s);
        exit(1);
    }
    return (int)v;
}

enum { MAX = 100 };

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "utilizare: %s <octeți în slab> <octeți pe obiect> <+câte | -slab>...\n", argv[0]); return 1; }
    int slab = numar(argv[1], 1), obiect = numar(argv[2], 1), folosite[MAX] = {0}, n = 0;
    int cap = slab / obiect;                                // obiecte într-un slab
    if (cap == 0) { fprintf(stderr, "obiectul nu încape în slab\n"); return 1; }
    printf("obiecte pe slab: %d, octeți nefolosiți: %d\n", cap, slab % obiect);
    for (int i = 3; i < argc; i++) {
        if (argv[i][0] == '+') {
            for (int k = numar(argv[i] + 1, 1); k > 0; k--) {
                int s = 0;
                while (s < n && (folosite[s] == 0 || folosite[s] == cap)) s++;  // 1. un slab parțial
                if (s == n) for (s = 0; s < n && folosite[s] != 0; s++) ;       // 2. un slab gol
                if (s == n) {                                                   // 3. un slab nou
                    if (n == MAX) { fprintf(stderr, "prea multe slab-uri\n"); return 1; }
                    n++;
                }
                folosite[s]++;
            }
        } else if (argv[i][0] == '-') {
            int s = numar(argv[i] + 1, 1) - 1;
            if (s >= n || folosite[s] == 0) { fprintf(stderr, "nimic de eliberat în slab-ul %d\n", s + 1); return 1; }
            folosite[s]--;                                  // obiectul devine liber, slab-ul rămâne în cache
        } else { fprintf(stderr, "operație invalidă: %s\n", argv[i]); return 1; }
        printf("%s:", argv[i]);
        for (int s = 0; s < n; s++) printf(" %d/%d %s%s", folosite[s], cap, folosite[s] == cap ? "plin" : folosite[s] ? "parțial" : "gol", s + 1 < n ? "," : "");
        puts("");
    }
    return 0;
}
// #endregion
