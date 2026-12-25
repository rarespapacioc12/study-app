// #region solutie
#include <stdio.h>
#include <stdlib.h>

#define MAX 100

/* prog durata... : pentru fiecare cuanta, turnaround mediu si numarul de schimbari de context (RR, sosire 0) */
int main(int argc, char *argv[])
{
    int n = argc - 1, durata[MAX], qmax = 0;
    if (n < 1 || n > MAX) {
        fprintf(stderr, "utilizare: %s durata...\n", argv[0]);
        return 1;
    }
    for (int i = 0; i < n; i++) {
        durata[i] = atoi(argv[i + 1]);
        if (durata[i] <= 0) {
            fprintf(stderr, "durata gresita: %s\n", argv[i + 1]);
            return 1;
        }
        if (durata[i] > qmax)
            qmax = durata[i];
    }
    for (int q = 1; q <= qmax; q++) {
        int ramas[MAX], t = 0, felii = 0, gata = 0;
        double suma = 0;
        for (int i = 0; i < n; i++)
            ramas[i] = durata[i];
        while (gata < n) /* toate sosesc la 0, deci RR = ture prin procesele neterminate */
            for (int i = 0; i < n; i++) {
                if (ramas[i] == 0)
                    continue;
                int d = ramas[i] < q ? ramas[i] : q;
                t += d;
                felii++;
                ramas[i] -= d;
                if (ramas[i] == 0) {
                    suma += t;
                    gata++;
                }
            }
        printf("q=%d turnaround %.2f schimbari %d\n", q, suma / n, felii - 1);
    }
    return 0;
}
// #endregion
