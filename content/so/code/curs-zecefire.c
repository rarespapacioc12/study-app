// #region solutie
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define NUM_THREADS 10
struct bucata { long de_la, pana_la; long long suma; };

static void *aduna(void *arg) {             // aceeași operație, pe altă bucată de date
    struct bucata *b = arg;
    for (long x = b->de_la; x <= b->pana_la; x++) b->suma += x;
    return NULL;
}

int main(int argc, char *argv[]) {
    long n = argc == 2 ? atol(argv[1]) : -1;
    if (n < 0) { fprintf(stderr, "utilizare: %s <n >= 0>\n", argv[0]); return 1; }

    pthread_t workers[NUM_THREADS];
    struct bucata b[NUM_THREADS];           // un argument pentru fiecare thread, nu &i
    for (int i = 0; i < NUM_THREADS; i++) {
        b[i] = (struct bucata){ n * i / NUM_THREADS + 1, n * (i + 1) / NUM_THREADS, 0 };
        int e = pthread_create(&workers[i], NULL, aduna, &b[i]);
        if (e) { fprintf(stderr, "pthread_create: %s\n", strerror(e)); return 1; }
    }
    long long total = 0;
    for (int i = 0; i < NUM_THREADS; i++) {
        int e = pthread_join(workers[i], NULL);
        if (e) { fprintf(stderr, "pthread_join: %s\n", strerror(e)); return 1; }
        printf("thread %d: %ld..%ld suma %lld\n", i, b[i].de_la, b[i].pana_la, b[i].suma);
        total += b[i].suma;                 // doar main adună, deci nu există conflict
    }
    printf("total = %lld\n", total);
    return 0;
}
// #endregion
