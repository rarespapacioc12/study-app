// #region solutie
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX 100

struct proces {
    char nume[16];
    int sosire, durata, ramas, start, final;
    int in_coada; /* 1 dupa ce a sosit */
};
static struct proces p[MAX];
static int n;

static void eroare(const char *mesaj)
{
    fprintf(stderr, "%s\n", mesaj);
    exit(1);
}

/* O linie de intrare: nume sosire durata */
static void citeste(void)
{
    char linie[128], rest;
    while (fgets(linie, sizeof linie, stdin)) {
        if (n == MAX)
            eroare("prea multe procese");
        struct proces *x = &p[n++];
        if (sscanf(linie, "%15s %d %d %c", x->nume, &x->sosire, &x->durata, &rest) != 3
            || x->sosire < 0 || x->durata <= 0)
            eroare("linie gresita");
        x->ramas = x->durata;
        x->start = -1;
    }
    if (n == 0)
        eroare("niciun proces");
}

/* Procesul i (sau -1 = CPU liber) ocupa procesorul in [a, b); segmentele vecine se unesc. */
static void ruleaza(int i, int a, int b)
{
    static int ultim = -2, inceput;
    if (i != ultim) {
        if (ultim != -2)
            printf(" %s:%d-%d", ultim < 0 ? "-" : p[ultim].nume, inceput, a);
        ultim = i;
        inceput = a;
    }
    if (i >= 0) {
        if (p[i].start < 0)
            p[i].start = a;
        p[i].ramas -= b - a;
        p[i].final = b;
    }
}

static void rezultate(int t)
{
    double sa = 0, st = 0, sr = 0;
    ruleaza(-3, t, t); /* scrie ultimul segment */
    printf("\n");
    for (int i = 0; i < n; i++) {
        int turn = p[i].final - p[i].sosire;
        int astept = turn - p[i].durata, rasp = p[i].start - p[i].sosire;
        printf("%s asteptare %d turnaround %d raspuns %d\n", p[i].nume, astept, turn, rasp);
        sa += astept;
        st += turn;
        sr += rasp;
    }
    printf("medii %.2f %.2f %.2f\n", sa / n, st / n, sr / n);
}

static int coada[MAX], cap, cate; /* coada circulara de indici */

static void pune(int i)
{
    coada[(cap + cate++) % MAX] = i;
}

static int scoate(void)
{
    int i = coada[cap];
    cap = (cap + 1) % MAX;
    cate--;
    return i;
}

/* Pune in coada procesele sosite pana la momentul t, in ordinea sosirii. */
static void sosiri(int t)
{
    for (;;) {
        int best = -1;
        for (int i = 0; i < n; i++)
            if (!p[i].in_coada && p[i].sosire <= t && (best < 0 || p[i].sosire < p[best].sosire))
                best = i;
        if (best < 0)
            return;
        p[best].in_coada = 1;
        pune(best);
    }
}

int main(int argc, char *argv[])
{
    int q = argc == 2 ? atoi(argv[1]) : 0, t = 0;
    if (q <= 0)
        eroare("utilizare: prog cuanta < procese");
    citeste();
    printf("Gantt:");
    sosiri(0);
    for (int gata = 0; gata < n;) {
        if (cate == 0) {
            ruleaza(-1, t, t + 1);
            sosiri(++t);
            continue;
        }
        int i = scoate();
        int d = p[i].ramas < q ? p[i].ramas : q;
        ruleaza(i, t, t + d);
        t += d;
        sosiri(t); /* intai cei sositi pana acum, */
        if (p[i].ramas > 0)
            pune(i); /* apoi procesul intrerupt */
        else
            gata++;
    }
    rezultate(t);
    return 0;
}
// #endregion
