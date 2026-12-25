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
    if (argc < 3) { fprintf(stderr, "utilizare: %s <cadre> <mărime sau prioritate>...\n", argv[0]); return 1; }
    int m = numar(argv[1], 1), n = argc - 2, dat = 0;
    long long suma = 0;
    for (int i = 0; i < n; i++) suma += numar(argv[i + 2], 1);
    printf("egal: %d fiecare, rezervă %d\n", m / n, m % n);
    printf("proporțional:");
    for (int i = 0; i < n; i++) {
        int a = (int)((long long)numar(argv[i + 2], 1) * m / suma);     // partea întreagă din s_i / S * m
        printf(" %d", a);
        dat += a;
    }
    printf(", rezervă %d\n", m - dat);
    return 0;
}
// #endregion
