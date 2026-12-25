// #region solutie
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char *argv[]) {
    double s = argc >= 3 ? atof(argv[1]) : -1;
    if (s <= 0 || s > 1) { fprintf(stderr, "utilizare: %s <S in (0,1]> <N>...\n", argv[0]); return 1; }
    for (int i = 2; i < argc; i++) {
        int n = atoi(argv[i]);
        if (n < 1) { fprintf(stderr, "N trebuie sa fie >= 1\n"); return 1; }
        printf("S=%g N=%d speedup<=%.3f\n", s, n, 1 / (s + (1 - s) / n));
    }
    printf("limita: %.3f\n", 1 / s);
    return 0;
}
// #endregion
