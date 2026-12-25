// #region solutie
#include <pthread.h>
#include <sched.h>
#include <stdatomic.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX 16
static atomic_int lock = 0;
static atomic_bool waiting[MAX];
static int n, intrari;
static long contor = 0;                     // protejat de secțiunea critică

static int compare_and_swap(atomic_int *value, int expected, int new_value) {
    atomic_compare_exchange_strong(value, &expected, new_value);
    return expected;
}

static void *proces(void *arg) {
    int i = *(int *)arg;
    for (int k = 0; k < intrari; k++) {
        waiting[i] = 1;
        int key = 1;
        while (waiting[i] && key == 1) {
            key = compare_and_swap(&lock, 0, 1);
            if (key == 1) sched_yield();
        }
        waiting[i] = 0;

        contor++;                           // critical section

        int j = (i + 1) % n;                // caută circular următorul care așteaptă
        while (j != i && !waiting[j]) j = (j + 1) % n;
        if (j == i) lock = 0;               // nu așteaptă nimeni
        else waiting[j] = 0;                // îi predă direct lacătul; lock rămâne 1
    }
    return NULL;
}

int main(int argc, char *argv[]) {
    n = argc == 3 ? atoi(argv[1]) : 0;
    intrari = argc == 3 ? atoi(argv[2]) : 0;
    if (n < 1 || n > MAX || intrari < 1) { fprintf(stderr, "utilizare: %s <thread-uri 1..%d> <intrari>\n", argv[0], MAX); return 1; }
    pthread_t t[MAX];
    int id[MAX];
    for (int i = 0; i < n; i++) {
        id[i] = i;
        int e = pthread_create(&t[i], NULL, proces, &id[i]);
        if (e) { fprintf(stderr, "pthread_create: %s\n", strerror(e)); return 1; }
    }
    for (int i = 0; i < n; i++) {
        int e = pthread_join(t[i], NULL);
        if (e) { fprintf(stderr, "pthread_join: %s\n", strerror(e)); return 1; }
    }
    printf("contor = %ld\n", contor);
    return 0;
}
// #endregion
