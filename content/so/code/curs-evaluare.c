// #region solutie
#include <stdio.h>
#include <stdlib.h>

#define MAX 100

static int n, durata[MAX];

/* Asteptarea medie cand procesele ruleaza intreg, in ordinea data (sosire 0). */
static double in_ordine(const int ord[])
{
    int t = 0;
    double suma = 0;
    for (int k = 0; k < n; k++) {
        suma += t; /* cat a asteptat al k-lea */
        t += durata[ord[k]];
    }
    return suma / n;
}

static double rr(int q)
{
    int ramas[MAX], t = 0, gata = 0;
    double suma = 0;
    for (int i = 0; i < n; i++)
        ramas[i] = durata[i];
    while (gata < n)
        for (int i = 0; i < n; i++) {
            if (ramas[i] == 0)
                continue;
            int d = ramas[i] < q ? ramas[i] : q;
            t += d;
            ramas[i] -= d;
            if (ramas[i] == 0) {
                suma += t - durata[i];
                gata++;
            }
        }
    return suma / n;
}

int main(int argc, char *argv[])
{
    int q = argc > 2 ? atoi(argv[1]) : 0, ord[MAX];
    n = argc - 2;
    if (q <= 0 || n > MAX) {
        fprintf(stderr, "utilizare: %s cuanta durata...\n", argv[0]);
        return 1;
    }
    for (int i = 0; i < n; i++) {
        ord[i] = i;
        if ((durata[i] = atoi(argv[i + 2])) <= 0) {
            fprintf(stderr, "durata gresita: %s\n", argv[i + 2]);
            return 1;
        }
    }
    printf("FCFS %.2f\n", in_ordine(ord));
    for (int i = 1; i < n; i++) { /* sortare prin insertie dupa durata (stabila) */
        int x = ord[i], j = i;
        for (; j > 0 && durata[ord[j - 1]] > durata[x]; j--)
            ord[j] = ord[j - 1];
        ord[j] = x;
    }
    printf("SJF %.2f\n", in_ordine(ord));
    printf("RR(%d) %.2f\n", q, rr(q));
    return 0;
}
// #endregion
