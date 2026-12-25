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

enum { SLOWSCAN = 100, FASTSCAN = 8192 };

int main(int argc, char **argv) {
    if (argc != 5) { fprintf(stderr, "utilizare: %s <minfree> <desfree> <lotsfree> <pagini libere>\n", argv[0]); return 1; }
    int minfree = numar(argv[1], 0), desfree = numar(argv[2], minfree), lotsfree = numar(argv[3], desfree), libere = numar(argv[4], 0);
    if (lotsfree == 0) { fprintf(stderr, "lotsfree trebuie să fie pozitiv\n"); return 1; }
    if (libere >= lotsfree) { puts("scanrate 0: pageout nu lucrează"); return 0; }
    // dreapta din figură: fastscan la 0 pagini libere, slowscan la lotsfree
    double rata = FASTSCAN - (double)(FASTSCAN - SLOWSCAN) * libere / lotsfree;
    printf("scanrate %.0f: %s\n", rata, libere < minfree ? "începe swapping-ul" : libere < desfree ? "paginare intensificată" : "paginare");
    return 0;
}
// #endregion
