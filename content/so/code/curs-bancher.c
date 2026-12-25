// #region solutie
#include <stdio.h>
#include <stdlib.h>

#define N 20
#define M 10
int n, m, available[M], max[N][M], allocation[N][M], need[N][M];

int incape(const int *a, const int *b)             // a <= b pe toate componentele
{
    for (int j = 0; j < m; j++)
        if (a[j] > b[j])
            return 0;
    return 1;
}

int sigura(int *secventa)                          // algoritmul de siguranță (C8:27)
{
    int work[M], finish[N] = {0}, k = 0;
    for (int j = 0; j < m; j++)
        work[j] = available[j];
    for (int gasit = 1; gasit; ) {
        gasit = 0;
        for (int i = 0; i < n && !gasit; i++)
            if (!finish[i] && incape(need[i], work)) {
                for (int j = 0; j < m; j++)
                    work[j] += allocation[i][j];   // Ti termină și dă totul înapoi
                finish[i] = gasit = 1;
                secventa[k++] = i;
            }
    }
    return k == n;
}

void muta(int i, const int *r, int semn)           // alocă (semn 1) sau anulează (semn -1)
{
    for (int j = 0; j < m; j++) {
        available[j] -= semn * r[j];
        allocation[i][j] += semn * r[j];
        need[i][j] -= semn * r[j];
    }
}

void afiseaza(const int *secventa)
{
    for (int i = 0; i < n; i++)
        printf(" T%d", secventa[i]);
    printf("\n");
}

int citeste(int *v)                                // m numere nenegative
{
    for (int j = 0; j < m; j++)
        if (scanf("%d", &v[j]) != 1 || v[j] < 0)
            return 0;
    return 1;
}

int main(void)
{
    int s[N], r[M], i;
    int bine = scanf("%d %d", &n, &m) == 2 && n > 0 && n <= N && m > 0 && m <= M && citeste(available);
    for (i = 0; bine && i < n; i++)
        bine = citeste(allocation[i]);
    for (i = 0; bine && i < n; i++)
        bine = citeste(max[i]) && incape(allocation[i], max[i]);
    if (!bine) {
        fprintf(stderr, "date greșite: n m, Available, Allocation, Max, apoi cereri „i r1 ... rm”\n");
        return EXIT_FAILURE;
    }
    for (i = 0; i < n; i++) {
        printf("Need T%d:", i);
        for (int j = 0; j < m; j++)
            printf(" %d", need[i][j] = max[i][j] - allocation[i][j]);
        printf("\n");
    }
    if (sigura(s)) {
        printf("stare sigură:");
        afiseaza(s);
    } else {
        printf("stare nesigură\n");
    }
    while (scanf("%d", &i) == 1 && i >= 0 && i < n && citeste(r)) {   // cererile (C8:28)
        printf("cererea lui T%d: ", i);
        if (!incape(r, need[i])) {
            printf("eroare, peste maximul declarat\n");
        } else if (!incape(r, available)) {
            printf("așteaptă, resurse insuficiente\n");
        } else {
            muta(i, r, 1);                         // ne prefacem că am alocat
            if (sigura(s)) {
                printf("acordată,");
                afiseaza(s);
            } else {
                muta(i, r, -1);                    // revenim la starea veche
                printf("așteaptă, starea ar fi nesigură\n");
            }
        }
    }
    return 0;
}
// #endregion
