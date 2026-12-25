// #region solutie
#include <stdio.h>
#include <stdlib.h>

#define MAX 20
// O singură instanță din fiecare resursă. Linii: „T1 R1” = T1 cere R1, „R1 T2” = R1 este la T2.
int cere[MAX][MAX], detine[MAX], asteapta[MAX][MAX], ajunge[MAX][MAX];

int main(void)
{
    char x, y;
    int i, j, k, blocat = 0;
    while ((k = scanf(" %c%d %c%d", &x, &i, &y, &j)) == 4) {
        if (i < 1 || i >= MAX || j < 1 || j >= MAX || x == y || (x != 'T' && x != 'R') || (y != 'T' && y != 'R')) {
            fprintf(stderr, "arc greșit\n");
            return EXIT_FAILURE;
        }
        if (x == 'T')
            cere[i][j] = 1;
        else
            detine[i] = j;
    }
    if (k != EOF) {
        fprintf(stderr, "arc greșit\n");
        return EXIT_FAILURE;
    }
    printf("wait-for:");
    for (i = 1; i < MAX; i++)
        for (j = 1; j < MAX; j++)
            for (k = 1; k < MAX; k++)
                if (cere[i][k] && detine[k] == j && !asteapta[i][j]) {   // Ti -> Rk -> Tj devine Ti -> Tj
                    asteapta[i][j] = ajunge[i][j] = 1;
                    printf(" T%d>T%d", i, j);
                }
    printf("\npe un circuit:");
    for (k = 1; k < MAX; k++)                      // închiderea tranzitivă
        for (i = 1; i < MAX; i++)
            for (j = 1; j < MAX; j++)
                if (ajunge[i][k] && ajunge[k][j])
                    ajunge[i][j] = 1;
    for (i = 1; i < MAX; i++)
        if (ajunge[i][i]) {                        // se așteaptă, indirect, pe el însuși
            printf(" T%d", i);
            blocat = 1;
        }
    printf("%s\n", blocat ? "" : " niciun fir");
    return 0;
}
// #endregion
