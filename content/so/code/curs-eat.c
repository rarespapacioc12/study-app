// #region solutie
#include <stdio.h>
#include <stdlib.h>

// ./prog rata_hit acces_memorie [cautare_TLB] [niveluri]
int main(int argc, char **argv) {
    double h = argc > 2 ? atof(argv[1]) : -1, mem = argc > 2 ? atof(argv[2]) : 0;
    double tlb = argc > 3 ? atof(argv[3]) : 0;
    int niveluri = argc > 4 ? atoi(argv[4]) : 1;
    if (h < 0 || h > 1 || mem <= 0 || tlb < 0 || niveluri < 1) {
        fprintf(stderr, "utilizare: %s rata_hit acces_memorie [cautare_TLB] [niveluri]\n", argv[0]);
        return 1;
    }
    double hit = tlb + mem, miss = tlb + (niveluri + 1) * mem;
    double eat = h * hit + (1 - h) * miss;
    printf("hit: %g ns, miss: %g ns\nEAT = %g ns, încetinire %g%%\n", hit, miss, eat, (eat / mem - 1) * 100);
    return 0;
}
// #endregion
