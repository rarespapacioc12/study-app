// #region solutie
#include <pthread.h>
#include <sched.h>
#include <stdatomic.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static atomic_int turn;                     // operațiile pe variabile atomice nu se reordonează între ele
static atomic_bool flag[2];
static int intrari;
static long contor = 0;                     // variabilă obișnuită, protejată de secțiunea critică

static void *proces(void *arg) {
    int i = *(int *)arg, j = 1 - i;
    for (int k = 0; k < intrari; k++) {
        flag[i] = 1;                        // vreau să intru
        turn = j;                           // dar îi dau celuilalt întâietate
        while (flag[j] && turn == j) sched_yield();
        contor++;                           // critical section
        flag[i] = 0;
    }
    return NULL;
}

int main(int argc, char *argv[]) {
    intrari = argc == 2 ? atoi(argv[1]) : 0;
    if (intrari < 1) { fprintf(stderr, "utilizare: %s <intrari >= 1>\n", argv[0]); return 1; }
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
    printf("contor = %ld\n", contor);
    return 0;
}
// #endregion
