// #region solutie
#include <pthread.h>
#include <stdio.h>
#include <string.h>

#define PASI 1000000
static int a = 0;
static pthread_mutex_t mtx;

static void *incrementeaza(void *arg) {
    (void)arg;
    for (int i = 0; i < PASI; i++) {
        int e = pthread_mutex_lock(&mtx);
        if (e) { fprintf(stderr, "pthread_mutex_lock: %s\n", strerror(e)); return &mtx; }
        a = a + 1;                              // zona critică
        e = pthread_mutex_unlock(&mtx);
        if (e) { fprintf(stderr, "pthread_mutex_unlock: %s\n", strerror(e)); return &mtx; }
    }
    return NULL;
}

int main(void) {
    int e = pthread_mutex_init(&mtx, NULL);     // înainte de crearea thread-urilor
    if (e) { fprintf(stderr, "pthread_mutex_init: %s\n", strerror(e)); return 1; }
    pthread_t t[2];
    for (int i = 0; i < 2; i++) {
        e = pthread_create(&t[i], NULL, incrementeaza, NULL);
        if (e) { fprintf(stderr, "pthread_create: %s\n", strerror(e)); return 1; }
    }
    int esec = 0;
    for (int i = 0; i < 2; i++) {
        void *r;
        e = pthread_join(t[i], &r);
        if (e) { fprintf(stderr, "pthread_join: %s\n", strerror(e)); return 1; }
        if (r != NULL) esec = 1;
    }
    pthread_mutex_destroy(&mtx);                // nimeni nu îl mai folosește
    if (esec) return 1;
    printf("a = %d\n", a);
    return 0;
}
// #endregion
