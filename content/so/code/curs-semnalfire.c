// #region solutie
#include <pthread.h>
#include <signal.h>
#include <stdatomic.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

#define FIRE 3
static _Thread_local volatile sig_atomic_t numar = -1;      // indicele thread-ului curent
static atomic_int primite[FIRE], gata = 0;

static void verifica(int e, const char *ce) {
    if (e) { fprintf(stderr, "%s: %s\n", ce, strerror(e)); exit(1); }
}

static void handler(int semnal) {
    (void)semnal;
    if (numar >= 0) primite[numar]++;                       // rulează în thread-ul care a primit semnalul
}

static void *lucrator(void *arg) {
    numar = *(int *)arg;
    while (!gata) usleep(1000);
    return NULL;
}

static void *dedicat(void *arg) {                           // singurul care tratează SIGUSR2
    sigset_t *set = arg;
    static int semnal;
    verifica(sigwait(set, &semnal), "sigwait");
    return &semnal;
}

int main(void) {
    struct sigaction sa = { 0 };
    sa.sa_handler = handler;
    sigemptyset(&sa.sa_mask);
    if (sigaction(SIGUSR1, &sa, NULL) == -1) { perror("sigaction"); return 1; }

    sigset_t set;                                           // blocat înainte de creare: masca se moștenește
    sigemptyset(&set);
    sigaddset(&set, SIGUSR2);
    verifica(pthread_sigmask(SIG_BLOCK, &set, NULL), "pthread_sigmask");

    pthread_t t[FIRE], d;
    int id[FIRE];
    for (int i = 0; i < FIRE; i++) {
        id[i] = i;
        verifica(pthread_create(&t[i], NULL, lucrator, &id[i]), "pthread_create");
    }
    verifica(pthread_create(&d, NULL, dedicat, &set), "pthread_create");

    while (primite[1] == 0) {                               // 1. semnal pentru un anumit thread
        verifica(pthread_kill(t[1], SIGUSR1), "pthread_kill");
        usleep(1000);
    }
    if (kill(getpid(), SIGUSR2) == -1) { perror("kill"); return 1; }    // 2. semnal pentru tot procesul
    void *r;
    verifica(pthread_join(d, &r), "pthread_join");
    gata = 1;
    for (int i = 0; i < FIRE; i++) verifica(pthread_join(t[i], NULL), "pthread_join");

    for (int i = 0; i < FIRE; i++) printf("thread %d: %s\n", i, primite[i] ? "a primit SIGUSR1" : "nimic");
    printf("thread dedicat: %s\n", *(int *)r == SIGUSR2 ? "a primit SIGUSR2" : "altceva");
    return 0;
}
// #endregion
