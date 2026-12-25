// #region solutie
#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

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

static int citeste(char *s, int *v) {                       // listă de forma 7,2,9
    int n = 0;
    for (char *t = strtok(s, ","); t != NULL; t = strtok(NULL, ",")) {
        if (n == MAX) { fprintf(stderr, "listă prea lungă\n"); exit(1); }
        v[n++] = numar(t, 0);
    }
    return n;
}
static void afiseaza(const char *nume, const int *v, int n) {
    printf("%s:", nume);
    for (int i = 0; i < n; i++) printf(" %d", v[i]);
    puts("");
}

int main(int argc, char **argv) {
    if (argc != 4) { fprintf(stderr, "utilizare: %s <câte cadre se comprimă> <cadre libere> <cadre modificate>\n", argv[0]); return 1; }
    int liber[2 * MAX], modif[MAX], k = numar(argv[1], 1);
    int nl = citeste(argv[2], liber), nm = citeste(argv[3], modif);
    if (nl == 0 || k > nm) { fprintf(stderr, "este nevoie de un cadru liber și de %d cadre modificate\n", k); return 1; }
    int comprimat = liber[0];                               // primul cadru liber primește versiunile comprimate
    memmove(liber, liber + 1, --nl * sizeof *liber);
    memcpy(liber + nl, modif, k * sizeof *modif);           // cadrele comprimate devin libere
    nl += k;
    afiseaza("libere", liber, nl);
    afiseaza("modificate", modif + k, nm - k);
    afiseaza("comprimate", &comprimat, 1);
    return 0;
}
// #endregion
