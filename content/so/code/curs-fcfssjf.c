// #region solutie
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX 100

struct proces {
    char nume[16];
    int sosire, durata, ramas, start, final;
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

/* Alege dintre procesele sosite: FCFS dupa sosire, SJF dupa durata; la egalitate, primul sosit. */
static int alege(int t, int sjf)
{
    int best = -1;
    for (int i = 0; i < n; i++) {
        if (p[i].ramas == 0 || p[i].sosire > t)
            continue;
        if (best < 0 || (sjf && p[i].durata < p[best].durata)
            || ((!sjf || p[i].durata == p[best].durata) && p[i].sosire < p[best].sosire))
            best = i;
    }
    return best;
}

int main(int argc, char *argv[])
{
    if (argc != 2 || (strcmp(argv[1], "fcfs") != 0 && strcmp(argv[1], "sjf") != 0))
        eroare("utilizare: prog fcfs|sjf < procese");
    citeste();
    printf("Gantt:");
    int t = 0;
    for (int gata = 0; gata < n;) {
        int i = alege(t, strcmp(argv[1], "sjf") == 0);
        if (i < 0) { /* nu a sosit nimeni: CPU liber o unitate */
            ruleaza(-1, t, t + 1);
            t++;
            continue;
        }
        int d = p[i].durata; /* fara intrerupere: tot burst-ul */
        ruleaza(i, t, t + d);
        t += d;
        gata++;
    }
    rezultate(t);
    return 0;
}
// #endregion
