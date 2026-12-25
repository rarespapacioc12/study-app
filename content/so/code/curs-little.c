// #region solutie
#include <stdio.h>
#include <stdlib.h>

#define MAX 100

/* prog sosire:durata ... (FCFS, in ordinea sosirii): masoara n, lambda si W din coada ready */
int main(int argc, char *argv[])
{
    int k = argc - 1, sosire[MAX], start[MAX], liber = 0;
    double suma_w = 0, suma_lungimi = 0;
    if (k < 1 || k > MAX) {
        fprintf(stderr, "utilizare: %s sosire:durata...\n", argv[0]);
        return 1;
    }
    for (int i = 0; i < k; i++) {
        int durata;
        if (sscanf(argv[i + 1], "%d:%d", &sosire[i], &durata) != 2 || sosire[i] < 0 || durata <= 0
            || (i > 0 && sosire[i] < sosire[i - 1])) {
            fprintf(stderr, "proces gresit: %s\n", argv[i + 1]);
            return 1;
        }
        start[i] = liber > sosire[i] ? liber : sosire[i];
        liber = start[i] + durata;
        suma_w += start[i] - sosire[i];
    }
    for (int t = 0; t < liber; t++) /* lungimea cozii in fiecare unitate de timp */
        for (int i = 0; i < k; i++)
            if (sosire[i] <= t && t < start[i])
                suma_lungimi++;
    double lambda = (double)k / liber, w = suma_w / k;
    printf("n = %.3f\nlambda = %.3f\nW = %.3f\nlambda * W = %.3f\n", suma_lungimi / liber, lambda, w, lambda * w);
    return 0;
}
// #endregion
