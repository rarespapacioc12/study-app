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

enum { MAXPAG = 64 };

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "utilizare: %s <interval timer> <biți păstrați> <pagină>...\n", argv[0]); return 1; }
    int interval = numar(argv[1], 1), nbiti = numar(argv[2], 1), m = argc - 3, diferente = 0;
    int bit[MAXPAG] = {0}, ultima[MAXPAG];                  // ultima = momentul ultimei referințe, pentru varianta exactă
    unsigned istoric[MAXPAG] = {0};
    if (nbiti > 16 || interval > 1000000) { fprintf(stderr, "cel mult 16 biți și interval 1000000\n"); return 1; }
    for (int p = 0; p < MAXPAG; p++) ultima[p] = INT_MIN / 2;
    for (int t = 1; t <= m; t++) {
        int p = numar(argv[t + 2], 0);
        if (p >= MAXPAG) { fprintf(stderr, "pagina trebuie să fie sub %d\n", MAXPAG); return 1; }
        bit[p] = 1; ultima[p] = t;                          // bitul îl pune hardware-ul
        printf("t=%d exact {", t);
        int dif = 0;
        for (int q = 0; q < MAXPAG; q++) if (ultima[q] > t - interval * nbiti) printf(" %d", q);
        printf(" } aproximat {");
        for (int q = 0; q < MAXPAG; q++) {
            int in = bit[q] || istoric[q];
            if (in) printf(" %d", q);
            if (in != (ultima[q] > t - interval * nbiti)) dif = 1;
        }
        printf(" }%s\n", dif ? " diferă" : "");
        diferente += dif;
        if (t % interval == 0)                              // timer: copiem bitul în istoric și îl ștergem
            for (int q = 0; q < MAXPAG; q++) {
                istoric[q] = (istoric[q] << 1 | (unsigned)bit[q]) & ((1u << nbiti) - 1);
                bit[q] = 0;
            }
    }
    printf("momente cu diferențe: %d din %d\n", diferente, m);
    return 0;
}
// #endregion
