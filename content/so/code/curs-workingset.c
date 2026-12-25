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

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "utilizare: %s <delta> <pagină>...\n", argv[0]); return 1; }
    int delta = numar(argv[1], 1), m = argc - 2;
    int *r = malloc(m * sizeof *r);
    if (r == NULL) { perror("malloc"); return 1; }
    for (int i = 0; i < m; i++) r[i] = numar(argv[i + 2], 0);
    for (int t = 0; t < m; t++) {
        int de = t - delta + 1 > 0 ? t - delta + 1 : 0, wss = 0;    // fereastra este [de, t]
        for (int i = de; i <= t; i++) {
            int j = i + 1;
            while (j <= t && r[j] != r[i]) j++;
            if (j > t) wss++;                               // numărăm doar ultima apariție din fereastră
        }
        printf("t=%d pagina %d WSS=%d {", t + 1, r[t], wss);
        for (int ultim = -1, scrise = 0; scrise < wss; scrise++) {  // paginile, în ordine crescătoare
            int min = INT_MAX;
            for (int i = de; i <= t; i++) if (r[i] > ultim && r[i] < min) min = r[i];
            printf(scrise ? ", %d" : "%d", min);
            ultim = min;
        }
        puts("}");
    }
    free(r);
    return 0;
}
// #endregion
