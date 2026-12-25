// #region solutie
#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>

static double real(const char *s, double max) { // număr între 0 și max
    char *e;
    errno = 0;
    double v = strtod(s, &e);
    if (e == s || *e != 0 || errno != 0 || !(v >= 0 && v <= max)) {
        fprintf(stderr, "argument invalid: %s\n", s);
        exit(1);
    }
    return v;
}

int main(int argc, char **argv) {
    if (argc != 5) { fprintf(stderr, "utilizare: %s <s pagini> <alfa> <cost page fault> <cost pagină adusă degeaba>\n", argv[0]); return 1; }
    double s = real(argv[1], 1e9), alfa = real(argv[2], 1), cf = real(argv[3], 1e9), ci = real(argv[4], 1e9);
    if (cf + ci == 0) { fprintf(stderr, "costurile nu pot fi amândouă 0\n"); return 1; }
    double castig = s * alfa * cf, risipa = s * (1 - alfa) * ci;
    printf("page fault-uri evitate: %g, câștig %g\n", s * alfa, castig);
    printf("pagini inutile: %g, risipă %g\n", s * (1 - alfa), risipa);
    double prag = ci / (cf + ci), d = alfa - prag;          // câștig > risipă <=> alfa > ci / (cf + ci)
    printf("prag alfa: %g, prepaging %s\n", prag, d > 1e-12 ? "câștigă" : d < -1e-12 ? "pierde" : "este la egalitate");
    return 0;
}
// #endregion
