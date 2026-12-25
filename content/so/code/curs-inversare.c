// #region solutie
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

// Simulare pe un procesor, cu prioritate preemptivă. Lucrul fiecărui proces:
// `inainte` unități fără lock, `critic` unități cu lock, `dupa` unități fără lock.
struct proces { const char *nume; int prio, sosire, inainte, critic, dupa; };

int main(int argc, char **argv)
{
    if (argc != 2 || (strcmp(argv[1], "fara") && strcmp(argv[1], "mostenire"))) {
        fprintf(stderr, "utilizare: %s fara|mostenire\n", argv[0]);
        return EXIT_FAILURE;
    }
    int mostenire = !strcmp(argv[1], "mostenire");
    struct proces p[] = {{"L", 1, 0, 1, 3, 1}, {"H", 3, 2, 0, 2, 0}, {"M", 2, 3, 4, 0, 0}};
    int facut[3] = {0}, detine = -1, ramase = 3;      // detine = cine are lock-ul
    const char *curent = NULL;
    int start = 0, t;

    for (t = 0; ramase; t++) {
        int ales = -1, prio_aleasa = 0, prio[3];
        for (int i = 0; i < 3; i++)
            prio[i] = p[i].prio;
        for (int i = 0; i < 3; i++) {                 // cine vrea lock-ul altuia este blocat
            int total = p[i].inainte + p[i].critic + p[i].dupa;
            int vrea = p[i].critic && facut[i] == p[i].inainte && detine != i;
            if (t < p[i].sosire || facut[i] == total)
                prio[i] = 0;
            else if (vrea && detine != -1) {
                if (mostenire && prio[detine] < p[i].prio)
                    prio[detine] = p[i].prio;         // deținătorul moștenește prioritatea
                prio[i] = 0;
            }
        }
        for (int i = 0; i < 3; i++)
            if (prio[i] > prio_aleasa) {
                ales = i;
                prio_aleasa = prio[i];
            }
        if (p[ales].critic && facut[ales] == p[ales].inainte)
            detine = ales;                            // ia lock-ul
        if (curent != p[ales].nume) {
            if (curent)
                printf("%s:%d-%d ", curent, start, t);
            curent = p[ales].nume;
            start = t;
        }
        facut[ales]++;
        if (detine == ales && facut[ales] == p[ales].inainte + p[ales].critic)
            detine = -1;                              // eliberează lock-ul
        if (facut[ales] == p[ales].inainte + p[ales].critic + p[ales].dupa)
            ramase--;
    }
    printf("%s:%d-%d\n", curent, start, t);
    return 0;
}
// #endregion
