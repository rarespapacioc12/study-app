// #region solutie
#include <stdio.h>
#include <string.h>

#define MAX 100
struct bloc { char nume[16]; long start, dim; } b[MAX];     // nume „-” = gol
int n;

static void sterge(int i) { memmove(b + i, b + i + 1, (size_t)(--n - i) * sizeof *b); }

static int aloca(const char *nume, long dim) {              // first-fit
    for (int i = 0; i < n; i++) {
        if (strcmp(b[i].nume, "-") || b[i].dim < dim) continue;
        if (b[i].dim > dim) {                               // restul rămâne gol, după proces
            if (n == MAX) return 0;
            memmove(b + i + 1, b + i, (size_t)(n++ - i) * sizeof *b);
            b[i + 1].start += dim;
            b[i + 1].dim -= dim;
            b[i].dim = dim;
        }
        strcpy(b[i].nume, nume);
        return 1;
    }
    return 0;
}

static int elibereaza(const char *nume) {
    for (int i = 0; i < n; i++) {
        if (strcmp(b[i].nume, nume)) continue;
        strcpy(b[i].nume, "-");
        if (i + 1 < n && !strcmp(b[i + 1].nume, "-")) { b[i].dim += b[i + 1].dim; sterge(i + 1); }
        if (i > 0 && !strcmp(b[i - 1].nume, "-")) { b[i - 1].dim += b[i].dim; sterge(i); }
        return 1;
    }
    return 0;
}

// Intrare: dimensiunea memoriei, apoi „+ nume dim” (sosește) sau „. nume” (se termină).
int main(void) {
    char op, nume[16];
    long dim;
    if (scanf("%ld", &dim) != 1 || dim <= 0) { fprintf(stderr, "date greșite\n"); return 1; }
    b[n++] = (struct bloc){ "-", 0, dim };
    while (scanf(" %c %15s", &op, nume) == 2) {
        int ok;
        if (!strcmp(nume, "-")) { fprintf(stderr, "nume rezervat\n"); return 1; }
        if (op == '+') {
            if (scanf("%ld", &dim) != 1 || dim <= 0) { fprintf(stderr, "date greșite\n"); return 1; }
            ok = aloca(nume, dim);
        } else ok = elibereaza(nume);
        printf("%c %s%s:", op, nume, ok ? "" : " (nu se poate)");
        for (int i = 0; i < n; i++) printf(" %s[%ld,%ld)", b[i].nume, b[i].start, b[i].start + b[i].dim);
        printf("\n");
    }
    return 0;
}
// #endregion
