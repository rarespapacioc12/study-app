// #region solutie
#include <stdio.h>
#include <string.h>

// Explorează toate stările lui Peterson. Un pas = o singură citire sau scriere din memorie.
// Pașii unui proces: 0 și 1 = cele două scrieri, 2 = testează flag[j], 3 = testează turn, 4 = în secțiunea critică.
struct stare { int pc[2], flag[2], turn; };

static int cod(struct stare s) { return (((s.pc[0] * 5 + s.pc[1]) * 2 + s.flag[0]) * 2 + s.flag[1]) * 2 + s.turn; }

static struct stare pas(struct stare s, int i, int inversat, char *text) {
    int j = 1 - i;
    switch (s.pc[i]) {
    case 0: case 1:
        if ((s.pc[i] == 0) != inversat) { s.flag[i] = 1; sprintf(text, "P%d: flag[%d]=true", i, i); }
        else { s.turn = j; sprintf(text, "P%d: turn=%d", i, j); }
        s.pc[i]++;
        break;
    case 2:
        sprintf(text, "P%d: flag[%d] este %s", i, j, s.flag[j] ? "true" : "false");
        s.pc[i] = s.flag[j] ? 3 : 4;
        break;
    case 3:
        sprintf(text, "P%d: turn este %d", i, s.turn);
        s.pc[i] = s.turn == j ? 2 : 4;
        break;
    default:
        s.flag[i] = 0; s.pc[i] = 0;
        sprintf(text, "P%d: iese", i);
    }
    return s;
}

static void exploreaza(const char *nume, int inversat) {
    static struct stare coada[200];
    int parinte[200], vazut[200] = { 0 }, n = 0;
    char text[200][40];
    coada[n++] = (struct stare){ { 0, 0 }, { 0, 0 }, 0 };
    vazut[cod(coada[0])] = 1;
    parinte[0] = -1;
    for (int k = 0; k < n; k++) {                               // BFS, deci primul contraexemplu e cel mai scurt
        if (coada[k].pc[0] == 4 && coada[k].pc[1] == 4) {
            int drum[200], l = 0;
            for (int x = k; parinte[x] >= 0; x = parinte[x]) drum[l++] = x;
            printf("%s: AMBELE in sectiunea critica\n", nume);
            while (l) printf("  %s\n", text[drum[--l]]);
            return;
        }
        for (int i = 0; i < 2; i++) {
            char t[40];
            struct stare s = pas(coada[k], i, inversat, t);
            if (vazut[cod(s)]) continue;
            vazut[cod(s)] = 1;
            parinte[n] = k;
            strcpy(text[n], t);
            coada[n++] = s;
        }
    }
    printf("%s: excluziune mutuala in toate cele %d stari\n", nume, n);
}

int main(void) {
    exploreaza("flag, apoi turn", 0);
    exploreaza("turn, apoi flag", 1);
    return 0;
}
// #endregion
