// #region solutie
#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/resource.h>
#include <unistd.h>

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

enum { PAGINI = 256, DIM = 4096 };
static _Alignas(DIM) char zona[PAGINI * DIM];   // neinițializată: nu ocupă cadre până la prima atingere

static long pagefaults(void) {                  // page fault-uri rezolvate fără citire de pe disc
    struct rusage r;
    if (getrusage(RUSAGE_SELF, &r) < 0) { perror("getrusage"); exit(1); }
    return r.ru_minflt;
}

static int citeste(int k) {                     // citește câte un octet din primele k pagini
    volatile char *z = zona;                    // volatile: compilatorul nu elimină citirile
    int nenule = 0;
    for (int i = 0; i < k; i++) if (z[i * DIM] != 0) nenule++;
    return nenule;
}

int main(int argc, char **argv) {
    if (argc != 2) { fprintf(stderr, "utilizare: %s <pagini atinse>\n", argv[0]); return 1; }
    int k = numar(argv[1], 0);
    if (k > PAGINI) { fprintf(stderr, "cel mult %d pagini\n", PAGINI); return 1; }
    if (sysconf(_SC_PAGESIZE) != DIM) { fprintf(stderr, "programul presupune pagini de %d octeți\n", DIM); return 1; }
    pagefaults();                               // încălzire: codul funcției este deja în memorie
    long a = pagefaults();
    int nenule = citeste(k);
    long b = pagefaults();
    nenule += citeste(k);
    long c = pagefaults();
    printf("prima trecere: %ld page fault-uri\n", b - a);
    printf("a doua trecere: %ld page fault-uri\n", c - b);
    printf("octeți nenuli: %d\n", nenule);
    return 0;
}
// #endregion
