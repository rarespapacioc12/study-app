// #region solutie
#include <stdio.h>
#include <stdlib.h>

// ./prog N     N = blocuri alocate
int main(int argc, char **argv) {
    double n = argc == 2 ? atof(argv[1]) : 0;
    if (n <= 0) { fprintf(stderr, "utilizare: %s N\n", argv[0]); return 1; }
    double pierdut = 0.5 * n, total = n + pierdut;
    printf("pierdute: %g\ntotal: %g\nfracția pierdută: %.4f\n", pierdut, total, pierdut / total);
    return 0;
}
// #endregion
