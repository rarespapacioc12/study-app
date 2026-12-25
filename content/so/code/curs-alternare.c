// #region solutie
#include <pthread.h>
#include <sched.h>
#include <stdatomic.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX 100000
static atomic_int turn = 0;
static char ordine[2 * MAX + 1];
static int pozitie = 0, intrari;            // protejate de secțiunea critică

static void *proces(void *arg) {
    int i = *(int *)arg, j = 1 - i;
    for (int k = 0; k < intrari; k++) {
        while (turn == j) sched_yield();    // entry section (cedăm CPU în loc să îl ardem)
        ordine[pozitie++] = '0' + i;        // critical section
        turn = j;                           // exit section
    }
    return NULL;
}

int main(int argc, char *argv[]) {
    intrari = argc == 2 ? atoi(argv[1]) : 0;
    if (intrari < 1 || intrari > MAX) { fprintf(stderr, "utilizare: %s <1..%d>\n", argv[0], MAX); return 1; }
    pthread_t t[2];
    int id[2] = { 0, 1 };
    for (int i = 0; i < 2; i++) {
        int e = pthread_create(&t[i], NULL, proces, &id[i]);
        if (e) { fprintf(stderr, "pthread_create: %s\n", strerror(e)); return 1; }
    }
    for (int i = 0; i < 2; i++) {
        int e = pthread_join(t[i], NULL);
        if (e) { fprintf(stderr, "pthread_join: %s\n", strerror(e)); return 1; }
    }
    printf("%s\n", ordine);
    return 0;
}
// #endregion
