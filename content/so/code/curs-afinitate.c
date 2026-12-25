// #region solutie
#define _GNU_SOURCE
#include <sched.h>
#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    cpu_set_t permise, una;
    int ales = -1;

    if (sched_getaffinity(0, sizeof permise, &permise) < 0) {
        perror("sched_getaffinity");
        return 1;
    }
    for (int c = 0; c < CPU_SETSIZE; c++)
        if (CPU_ISSET(c, &permise))
            ales = c; /* ultimul procesor logic permis */
    printf("procesoare logice permise: %d\n", CPU_COUNT(&permise));

    CPU_ZERO(&una);
    CPU_SET(ales, &una);
    if (sched_setaffinity(0, sizeof una, &una) < 0) { /* hard affinity: doar pe "ales" */
        perror("sched_setaffinity");
        return 1;
    }
    for (int i = 0; i < 1000; i++) {
        int c = sched_getcpu();
        if (c < 0) {
            perror("sched_getcpu");
            return 1;
        }
        if (c != ales) {
            fprintf(stderr, "a rulat pe %d, nu pe %d\n", c, ales);
            return 1;
        }
        sched_yield();
    }
    printf("dupa fixare, 1000 de verificari pe acelasi procesor\n");
    return 0;
}
// #endregion
