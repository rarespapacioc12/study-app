// #region solutie
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX 100

struct proces {
    char nume[16];
    int sosire, durata, prio, ramas, start, final;
};
static struct proces p[MAX];
static int n;

static void eroare(const char *mesaj)
{
    fprintf(stderr, "%s\n", mesaj);
    exit(1);
}

/* O linie de intrare: nume sosire durata prioritate */
static void citeste(void)
{
    char linie[128], rest;
    while (fgets(linie, sizeof linie, stdin)) {
        if (n == MAX)
            eroare("prea multe procese");
        struct proces *x = &p[n++];
        if (sscanf(linie, "%15s %d %d %d %c", x->nume, &x->sosire, &x->durata, &x->prio, &rest) != 4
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

/* Numar mai mic = prioritate mai mare; la egalitate ramane procesul curent, apoi primul sosit. */
static int alege(int t, int curent)
{
    int best = -1;
    for (int i = 0; i < n; i++) {
        if (p[i].ramas == 0 || p[i].sosire > t)
            continue;
        if (best < 0 || p[i].prio < p[best].prio
            || (p[i].prio == p[best].prio && best != curent
                && (i == curent || p[i].sosire < p[best].sosire)))
            best = i;
    }
    return best;
}

int main(int argc, char *argv[])
{
    if (argc != 2 || (strcmp(argv[1], "cu") != 0 && strcmp(argv[1], "fara") != 0))
        eroare("utilizare: prog cu|fara < procese   (cu/fara intrerupere)");
    int preemptiv = strcmp(argv[1], "cu") == 0, t = 0, curent = -1;
    citeste();
    printf("Gantt:");
    for (int gata = 0; gata < n; t++) {
        /* fara intrerupere, alegem din nou doar cand CPU-ul s-a eliberat */
        if (preemptiv || curent < 0 || p[curent].ramas == 0)
            curent = alege(t, curent);
        ruleaza(curent, t, t + 1);
        if (curent >= 0 && p[curent].ramas == 0)
            gata++;
    }
    rezultate(t);
    return 0;
}
// #endregion
