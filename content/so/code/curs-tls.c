// #region solutie
#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#define FIRE 4
static _Thread_local int apeluri = 0;       // fiecare thread are copia lui

static void functie(void) { apeluri++; }    // valoarea se păstrează între apeluri

static void *ruleaza(void *arg) {
    int k = *(int *)arg;
    for (int i = 0; i < k; i++) functie();
    return (void *)(intptr_t)apeluri;
}

int main(void) {
    pthread_t t[FIRE];
    int k[FIRE] = { 1, 2, 3, 4 };
    for (int i = 0; i < FIRE; i++) {
        int e = pthread_create(&t[i], NULL, ruleaza, &k[i]);
        if (e) { fprintf(stderr, "pthread_create: %s\n", strerror(e)); return 1; }
    }
    for (int i = 0; i < FIRE; i++) {
        void *r;
        int e = pthread_join(t[i], &r);
        if (e) { fprintf(stderr, "pthread_join: %s\n", strerror(e)); return 1; }
        printf("thread %d: %d apeluri\n", i, (int)(intptr_t)r);
    }
    printf("main: %d apeluri\n", apeluri);
    return 0;
}
// #endregion
