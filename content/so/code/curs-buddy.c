// #region solutie
#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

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

enum { MAX = 2048 };
struct bloc { int adr, dim; char nume; };                   // nume = 0: bloc liber
static struct bloc b[MAX];                                  // blocurile, în ordinea adreselor
static int nb;

static void sterge(int i) { memmove(b + i, b + i + 1, (--nb - i) * sizeof *b); }

static void aloca(char nume, int cerere) {
    int ales = -1;
    for (int i = 0; i < nb; i++)                            // cel mai mic bloc liber în care încape
        if (b[i].nume == 0 && b[i].dim >= cerere && (ales < 0 || b[i].dim < b[ales].dim)) ales = i;
    if (ales < 0) { printf(" refuzat"); return; }
    while (b[ales].dim / 2 >= cerere) {                     // împărțim în doi „buddies”
        memmove(b + ales + 1, b + ales, (nb++ - ales) * sizeof *b);
        b[ales].dim /= 2;
        b[ales + 1].dim = b[ales].dim;
        b[ales + 1].adr = b[ales].adr + b[ales].dim;
    }
    b[ales].nume = nume;
    printf(" %d KB, pierdere internă %d KB", b[ales].dim, b[ales].dim - cerere);
}

static void elibereaza(char nume) {
    int i = 0;
    while (i < nb && b[i].nume != nume) i++;
    if (i == nb) { printf(" nu există"); return; }
    b[i].nume = 0;
    for (;;) {                                              // coalescență cât timp și perechea e liberă și întreagă
        int pereche = b[i].adr ^ b[i].dim, j = pereche > b[i].adr ? i + 1 : i - 1;
        if (j < 0 || j >= nb || b[j].adr != pereche || b[j].dim != b[i].dim || b[j].nume != 0) return;
        if (j < i) i = j;
        b[i].dim *= 2;
        sterge(i + 1);
    }
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "utilizare: %s <segment KB> <A=21 | -A>...\n", argv[0]); return 1; }
    int total = numar(argv[1], 1);
    if (total > 1024 || (total & (total - 1)) != 0) { fprintf(stderr, "segmentul trebuie să fie o putere a lui 2, cel mult 1024\n"); return 1; }
    b[0] = (struct bloc){0, total, 0}; nb = 1;
    for (int i = 2; i < argc; i++) {
        char *op = argv[i];
        printf("%s:", op);
        if (op[0] == '-' && op[1] != 0 && op[2] == 0) elibereaza(op[1]);
        else if (op[0] != 0 && op[0] != '-' && op[1] == '=') aloca(op[0], numar(op + 2, 1));
        else { fflush(stdout); fprintf(stderr, "operație invalidă: %s\n", op); return 1; }
        printf(" |");
        for (int k = 0; k < nb; k++) printf(" %c%d", b[k].nume ? b[k].nume : '.', b[k].dim);
        puts("");
    }
    return 0;
}
// #endregion
