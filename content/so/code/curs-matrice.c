// #region solutie
#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>

static int numar(const char *s, int min) {      // întreg valid, cel puțin min
    char *e;
    errno = 0;
    long v = strtol(s, &e, 10);
    if (*s == 0 || *e != 0 || errno != 0 || v < min || v > INT_MAX) {
        fprintf(stderr, "argument invalid: %s\n", s);
        exit(1);
    }
    return (int)v;
}

static int *folosit, *pagina, cadre, timp, faults;          // starea simulării LRU

static void acces(int p) {
    int v = 0;
    timp++;
    for (int k = 0; k < cadre; k++) {
        if (pagina[k] == p) { folosit[k] = timp; return; }
        if (folosit[k] < folosit[v]) v = k;
    }
    pagina[v] = p; folosit[v] = timp; faults++;
}
static void reia(void) {
    timp = faults = 0;
    for (int k = 0; k < cadre; k++) pagina[k] = -1, folosit[k] = 0;
}

int main(int argc, char **argv) {
    if (argc != 4) { fprintf(stderr, "utilizare: %s <n> <elemente pe pagină> <cadre>\n", argv[0]); return 1; }
    int n = numar(argv[1], 1), e = numar(argv[2], 1);
    cadre = numar(argv[3], 1);
    if (n > 512) { fprintf(stderr, "n cel mult 512\n"); return 1; }
    folosit = malloc(cadre * sizeof *folosit); pagina = malloc(cadre * sizeof *pagina);
    if (folosit == NULL || pagina == NULL) { perror("malloc"); return 1; }

    reia();                                                 // programul 1: coloană cu coloană
    for (int j = 0; j < n; j++)
        for (int i = 0; i < n; i++)
            acces((i * n + j) / e);                         // data[i][j] este al (i*n + j)-lea element
    printf("pe coloane: %d page faults\n", faults);

    reia();                                                 // programul 2: linie cu linie
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            acces((i * n + j) / e);
    printf("pe linii: %d page faults\n", faults);
    free(folosit); free(pagina);
    return 0;
}
// #endregion
