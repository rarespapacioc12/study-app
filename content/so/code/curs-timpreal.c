// #region solutie
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX 20

struct sarcina {
    char nume[16];
    int perioada, durata; /* termenul = sfarsitul perioadei */
    int ramas;            /* munca neterminata, cu tot cu cea intarziata */
    int urmator;          /* termenul instantei curente */
};
static struct sarcina s[MAX];
static int n;

static void eroare(const char *mesaj)
{
    fprintf(stderr, "%s\n", mesaj);
    exit(1);
}

/* Termenul celei mai vechi instante neterminate. */
static int termen(const struct sarcina *x)
{
    int instante = (x->ramas + x->durata - 1) / x->durata;
    return x->urmator - (instante - 1) * x->perioada;
}

/* RM: perioada minima. EDF: termenul minim; la egalitate, sarcina curenta. */
static int alege(int edf, int curent)
{
    int best = -1, kb = 0;
    for (int i = 0; i < n; i++) {
        if (s[i].ramas == 0)
            continue;
        int k = edf ? termen(&s[i]) : s[i].perioada;
        if (best < 0 || k < kb || (edf && k == kb && i == curent)) {
            best = i;
            kb = k;
        }
    }
    return best;
}

int main(int argc, char *argv[])
{
    int sfarsit = argc == 3 ? atoi(argv[2]) : 0, edf, curent = -1, inceput = 0;
    double u = 0;
    if (sfarsit <= 0 || (strcmp(argv[1], "rm") != 0 && strcmp(argv[1], "edf") != 0))
        eroare("utilizare: prog rm|edf sfarsit < sarcini   (nume perioada durata)");
    edf = strcmp(argv[1], "edf") == 0;
    int r;
    while (n < MAX && (r = scanf("%15s %d %d", s[n].nume, &s[n].perioada, &s[n].durata)) == 3) {
        if (s[n].durata <= 0 || s[n].durata > s[n].perioada)
            eroare("trebuie 0 < durata <= perioada");
        u += (double)s[n].durata / s[n].perioada;
        n++;
    }
    if (n == 0 || (n < MAX && r != EOF))
        eroare("intrare gresita");
    printf("incarcare %.3f %s\nGantt:", u, u <= 1 + 1e-9 ? "<= 1" : "> 1");

    char ratate[4096] = "";
    for (int t = 0; t <= sfarsit; t++) {
        for (int i = 0; i < n; i++)
            if (t % s[i].perioada == 0) {
                if (s[i].ramas > 0 && strlen(ratate) < sizeof ratate - 40) /* instanta veche nu e gata */
                    sprintf(ratate + strlen(ratate), "%s rateaza termenul %d\n", s[i].nume, t);
                if (t < sfarsit)
                    s[i].ramas += s[i].durata;
                s[i].urmator = t + s[i].perioada;
            }
        int i = t < sfarsit ? alege(edf, curent) : -2;
        if (i != curent || t == 0) {
            if (t > 0)
                printf(" %s:%d-%d", curent < 0 ? "-" : s[curent].nume, inceput, t);
            curent = i;
            inceput = t;
        }
        if (i >= 0)
            s[i].ramas--;
    }
    printf("\n%s", ratate[0] ? ratate : "toate termenele respectate\n");
    return 0;
}
// #endregion
