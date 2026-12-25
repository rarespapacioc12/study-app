// #region solutie
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX 30
static int m, p, n;
static double A[MAX][MAX], B[MAX][MAX], C[MAX][MAX];    // vizibile tuturor thread-urilor

struct poz { int i, j; };

static void *element(void *arg) {
    struct poz *q = arg;
    double s = 0;
    for (int k = 0; k < p; k++) s += A[q->i][k] * B[k][q->j];
    C[q->i][q->j] = s;              // fiecare thread scrie în altă celulă
    return NULL;
}

static int citeste(double M[MAX][MAX], int *linii, int *coloane) {
    if (scanf("%d %d", linii, coloane) != 2 || *linii < 1 || *linii > MAX || *coloane < 1 || *coloane > MAX) return 0;
    for (int i = 0; i < *linii; i++)
        for (int j = 0; j < *coloane; j++)
            if (scanf("%lf", &M[i][j]) != 1) return 0;
    return 1;
}

int main(void) {
    int p2;
    if (!citeste(A, &m, &p) || !citeste(B, &p2, &n)) { fprintf(stderr, "date de intrare gresite\n"); return 1; }
    if (p != p2) { fprintf(stderr, "dimensiuni incompatibile: %dx%d si %dx%d\n", m, p, p2, n); return 1; }

    static pthread_t thr[MAX * MAX];
    static struct poz poz[MAX * MAX];                   // câte un argument separat pentru fiecare thread
    int create = 0, eroare = 0;
    for (int i = 0; i < m && !eroare; i++)
        for (int j = 0; j < n && !eroare; j++) {
            poz[create] = (struct poz){ i, j };
            int e = pthread_create(&thr[create], NULL, element, &poz[create]);
            if (e) { fprintf(stderr, "pthread_create: %s\n", strerror(e)); eroare = 1; }
            else create++;
        }
    for (int t = 0; t < create; t++) {
        int e = pthread_join(thr[t], NULL);
        if (e) { fprintf(stderr, "pthread_join: %s\n", strerror(e)); eroare = 1; }
    }
    if (eroare) return 1;

    for (int i = 0; i < m; i++)
        for (int j = 0; j < n; j++) printf("%g%c", C[i][j], j == n - 1 ? '\n' : ' ');
    return 0;
}
// #endregion
