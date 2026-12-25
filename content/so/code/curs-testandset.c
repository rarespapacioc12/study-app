// #region solutie
#include <pthread.h>
#include <sched.h>
#include <stdatomic.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX 16
static atomic_bool lock = 0;
static int n, intrari;
static long contor = 0;                     // protejat de lock

static void acquire(void) {                 // spinlock: așteaptă în buclă
    while (atomic_exchange(&lock, 1))       // test_and_set: pune true și întoarce valoarea veche
        sched_yield();
}
static void release(void) { lock = 0; }

static void *proces(void *arg) {
    (void)arg;
    for (int k = 0; k < intrari; k++) {
        acquire();
        contor++;                           // critical section
        release();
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
