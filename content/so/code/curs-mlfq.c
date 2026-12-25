// #region solutie
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX 100

struct proces {
    char nume[16];
    int sosire, durata, ramas, start, final;
    int nivel, folosit; /* coada curenta (-1 = inca nesosit) si cat a consumat din cuanta */
    int ordine;         /* locul in coada: mai mic = mai in fata */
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

static const int cuanta[] = {8, 16}; /* Q0, Q1; Q2 este FCFS */
static int bilet;                    /* urmatorul numar de ordine */

static void intra(int i, int nivel)
{
    p[i].nivel = nivel;
    p[i].folosit = 0;
    p[i].ordine = bilet++;
}

int main(void)
{
    int t = 0;
    citeste();
    for (int i = 0; i < n; i++)
        p[i].nivel = -1;
    printf("Gantt:");
    for (int gata = 0; gata < n; t++) {
        for (int i = 0; i < n; i++) /* sosirile intra in Q0 */
            if (p[i].nivel < 0 && p[i].sosire <= t)
                intra(i, 0);
        /* prima coada nevida, primul din ea; cel intrerupt si-a pastrat locul si cuanta ramasa */
        int curent = -1;
        for (int i = 0; i < n; i++)
            if (p[i].nivel >= 0 && p[i].ramas > 0
                && (curent < 0 || p[i].nivel < p[curent].nivel
                    || (p[i].nivel == p[curent].nivel && p[i].ordine < p[curent].ordine)))
                curent = i;
        ruleaza(curent, t, t + 1);
        if (curent < 0)
            continue;
        p[curent].folosit++;
        if (p[curent].ramas == 0)
            gata++;
        else if (p[curent].nivel < 2 && p[curent].folosit == cuanta[p[curent].nivel])
            intra(curent, p[curent].nivel + 1); /* cuanta consumata: coboara */
    }
    rezultate(t);
    return 0;
}
// #endregion
