// #region solutie
#include <stdio.h>
#include <stdlib.h>

/* prog alfa tau0 t0 t1 ... : afiseaza tau0, tau1, ... */
int main(int argc, char *argv[])
{
    if (argc < 4) {
        fprintf(stderr, "utilizare: %s alfa tau0 burst...\n", argv[0]);
        return 1;
    }
    double alfa = atof(argv[1]), tau = atof(argv[2]);
    if (alfa < 0 || alfa > 1) {
        fprintf(stderr, "alfa trebuie sa fie in [0, 1]\n");
        return 1;
    }
    printf("%.2f", tau);
    for (int i = 3; i < argc; i++) {
        tau = alfa * atof(argv[i]) + (1 - alfa) * tau;
        printf(" %.2f", tau);
    }
    printf("\n");
    return 0;
}
// #endregion
