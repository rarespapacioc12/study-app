// #region solutie
#include <stdio.h>
#include <stdlib.h>

#define N 20
#define M 10
int n, m, available[M], allocation[N][M], request[N][M];

int citeste(int *v)
{
    for (int j = 0; j < m; j++)
        if (scanf("%d", &v[j]) != 1 || v[j] < 0)
            return 0;
    return 1;
}

// Algoritmul de detecție (C8:36, C8:37). `victima` este oprită forțat; -1 = nimeni.
// Întoarce câte fire rămân cu finish = 0. Ordinea terminării ajunge în `ordine`.
int detecteaza(int victima, int *finish, int *ordine, int *k)
{
    int work[M], ramase = 0;
    *k = 0;
    for (int j = 0; j < m; j++)
        work[j] = available[j];
    for (int i = 0; i < n; i++) {
        finish[i] = 1;
        for (int j = 0; j < m; j++)
            if (allocation[i][j] && i != victima)
                finish[i] = 0;                     // ține ceva: poate fi implicat
        if (i == victima)
            for (int j = 0; j < m; j++)
                work[j] += allocation[i][j];
    }
    for (int gasit = 1; gasit; ) {
        gasit = 0;
        for (int i = 0; i < n && !gasit; i++) {
            int merge = !finish[i];
            for (int j = 0; j < m; j++)
                if (request[i][j] > work[j])
                    merge = 0;
            if (merge) {
                for (int j = 0; j < m; j++)
                    work[j] += allocation[i][j];
                finish[i] = gasit = 1;
                ordine[(*k)++] = i;
            }
        }
    }
    for (int i = 0; i < n; i++)
        ramase += !finish[i];
    return ramase;
}

int main(void)
{
    int finish[N], ordine[N], k;
    int bine = scanf("%d %d", &n, &m) == 2 && n > 0 && n <= N && m > 0 && m <= M && citeste(available);
    for (int i = 0; bine && i < n; i++)
        bine = citeste(allocation[i]);
    for (int i = 0; bine && i < n; i++)
        bine = citeste(request[i]);
    if (!bine) {
        fprintf(stderr, "date greșite: n m, Available, Allocation, Request\n");
        return EXIT_FAILURE;
    }
    int ramase = detecteaza(-1, finish, ordine, &k);
    printf("termină:");
    for (int i = 0; i < k; i++)
        printf(" T%d", ordine[i]);
    printf("\n");
    if (!ramase) {
        printf("fără deadlock\n");
        return 0;
    }
    int blocat[N];
    printf("deadlock:");
    for (int i = 0; i < n; i++)
        if ((blocat[i] = !finish[i]))
            printf(" T%d", i);
    printf("\n");
    for (int i = 0; i < n; i++)
        if (blocat[i])
            printf("dacă oprim T%d, rămân blocate: %d\n", i, detecteaza(i, finish, ordine, &k));
    return 0;
}
// #endregion
