// #region solutie
#include <pthread.h>
#include <sched.h>
#include <stdatomic.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX 16
static atomic_int lock = 0;
static int n, intrari;
static long contor = 0;                     // protejat de lock

static int compare_and_swap(atomic_int *value, int expected, int new_value) {
    atomic_compare_exchange_strong(value, &expected, new_value);
    return expected;                        // la eșec, funcția C pune aici valoarea găsită
}

static void *proces(void *arg) {
    (void)arg;
    for (int k = 0; k < intrari; k++) {
        while (compare_and_swap(&lock, 0, 1) != 0) sched_yield();
        contor++;                           // critical section
        lock = 0;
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
