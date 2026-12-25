// #region solutie
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX 64
char nume[MAX][16];
int n, arc[MAX][MAX], stare[MAX], drum[MAX];   // stare: 0 nevizitat, 1 pe drumul curent, 2 terminat

int indice(const char *s)
{
    for (int i = 0; i < n; i++)
        if (!strcmp(nume[i], s))
            return i;
    if (n == MAX) {
        fprintf(stderr, "prea multe noduri\n");
        exit(EXIT_FAILURE);
    }
    snprintf(nume[n], sizeof nume[n], "%s", s);
    return n++;
}

int circuit(int u, int lung)                   // DFS; afișează primul circuit găsit
{
    stare[u] = 1;
    drum[lung++] = u;
    for (int v = 0; v < n; v++) {
        if (!arc[u][v])
            continue;
        if (stare[v] == 1) {                   // arc înapoi: am închis un circuit
            int i = 0;
            while (drum[i] != v)
                i++;
            printf("circuit:");
            for (; i < lung; i++)
                printf(" %s", nume[drum[i]]);
            printf(" %s\n", nume[v]);
            return 1;
        }
        if (stare[v] == 0 && circuit(v, lung))
            return 1;
    }
    stare[u] = 2;
    return 0;
}

int main(void)
{
    char a[16], b[16];
    int k;
    while ((k = scanf("%15s %15s", a, b)) == 2) {
        int i = indice(a), j = indice(b);
        arc[i][j] = 1;
    }
    if (k != EOF) {
        fprintf(stderr, "intrare: câte un arc pe linie, de exemplu T1 R1\n");
        return EXIT_FAILURE;
    }
    for (int u = 0; u < n; u++)
        if (stare[u] == 0 && circuit(u, 0))
            return 0;
    printf("fără circuit\n");
    return 0;
}
// #endregion
