// #region solutie
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char *argv[]) {
    if (argc != 3) { fprintf(stderr, "utilizare: %s cuanta schimbare\n", argv[0]); return 1; }
    double q = atof(argv[1]), s = atof(argv[2]);
    if (q <= 0 || s < 0) { fprintf(stderr, "timpi gresiti\n"); return 1; }
    printf("pierdut %.2f%%\n", 100 * s / (q + s));
    return 0;
}
// #endregion
