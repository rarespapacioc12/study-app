// #region solutie
#include <pthread.h>
#include <stdio.h>
#include <string.h>

#define PASI 1000000
// volatile: compilatorul face la fiecare pas load, add, store, în loc de o singură adunare a = a + 1000000.
// NU înseamnă atomic: programul are intenționat un race condition.
static volatile int a = 0;

static void *incrementeaza(void *arg) {
    (void)arg;
    for (int i = 0; i < PASI; i++) a = a + 1;
    return NULL;
}

int main(void) {
    pthread_t t[2];
    for (int i = 0; i < 2; i++) {
        int e = pthread_create(&t[i], NULL, incrementeaza, NULL);
        if (e) { fprintf(stderr, "pthread_create: %s\n", strerror(e)); return 1; }
    }
    for (int i = 0; i < 2; i++) {
        int e = pthread_join(t[i], NULL);
        if (e) { fprintf(stderr, "pthread_join: %s\n", strerror(e)); return 1; }
    }
    printf("a = %d\n", a);
    return 0;
}
// #endregion
