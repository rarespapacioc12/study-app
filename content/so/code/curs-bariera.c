// #region solutie
#include <pthread.h>
#include <sched.h>
#include <stdatomic.h>
#include <stdio.h>
#include <string.h>

static atomic_bool flag;
static int x;

static void *thread1(void *arg) {
    while (!atomic_load_explicit(&flag, memory_order_relaxed)) sched_yield();
    atomic_thread_fence(memory_order_seq_cst);      // memory_barrier(): flag e citit înaintea lui x
    *(int *)arg = x;
    return NULL;
}

static void *thread2(void *arg) {
    (void)arg;
    x = 100;
    atomic_thread_fence(memory_order_seq_cst);      // memory_barrier(): x e scris înaintea lui flag
    atomic_store_explicit(&flag, 1, memory_order_relaxed);
    return NULL;
}

int main(void) {
    int bune = 0;
    for (int r = 0; r < 1000; r++) {
        pthread_t a, b;
        int vazut = -1, e;
        x = 0;
        flag = 0;
        e = pthread_create(&a, NULL, thread1, &vazut);
        if (!e) e = pthread_create(&b, NULL, thread2, NULL);
        if (!e) e = pthread_join(a, NULL);
        if (!e) e = pthread_join(b, NULL);
        if (e) { fprintf(stderr, "pthread: %s\n", strerror(e)); return 1; }
        bune += vazut == 100;
    }
    printf("100 afisat in %d din 1000 de rulari\n", bune);
    return 0;
}
// #endregion
