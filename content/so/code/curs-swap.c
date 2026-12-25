// #region solutie
#include <stdio.h>
#include <stdlib.h>

// ./prog MB_scosi MB_adusi MB_pe_secunda [latenta_ms]
int main(int argc, char **argv) {
    double out = argc > 3 ? atof(argv[1]) : -1, in = argc > 3 ? atof(argv[2]) : -1;
    double rata = argc > 3 ? atof(argv[3]) : 0, lat = argc > 4 ? atof(argv[4]) : 0;
    if (out < 0 || in < 0 || rata <= 0 || lat < 0) {
        fprintf(stderr, "utilizare: %s MB_scosi MB_adusi MB_pe_secunda [latenta_ms]\n", argv[0]);
        return 1;
    }
    double t1 = out / rata * 1000 + lat, t2 = in / rata * 1000 + lat;
    printf("swap out: %g ms\nswap in: %g ms\ntotal: %g ms\n", t1, t2, t1 + t2);
    return 0;
}
// #endregion
