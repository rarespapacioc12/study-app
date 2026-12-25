// #region solutie
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

static atomic_int pornit, cerut;

static void verifica(int e, const char *ce) {
    if (e) { fprintf(stderr, "%s: %s\n", ce, strerror(e)); exit(1); }
}

static void curata(void *arg) { printf("curatare: %s\n", (char *)arg); }

static void *amanat(void *arg) {                    // starea implicită: enabled, deferred
    (void)arg;
    pthread_cleanup_push(curata, "worker amanat");
    pornit = 1;
    while (1) pthread_testcancel();                 // punct de anulare
    pthread_cleanup_pop(0);
    return NULL;
}

static void *protejat(void *arg) {
    (void)arg;
    pthread_cleanup_push(curata, "worker protejat");
    pthread_setcancelstate(PTHREAD_CANCEL_DISABLE, NULL);
    pornit = 1;
    while (!cerut) usleep(1000);                    // cererea vine cât timp anularea e dezactivată
    pthread_testcancel();                           // fără efect: cererea rămâne în așteptare
    printf("partea protejata s-a terminat\n");
    pthread_setcancelstate(PTHREAD_CANCEL_ENABLE, NULL);
    pthread_testcancel();                           // aici se execută anularea
    printf("nu se ajunge aici\n");
    pthread_cleanup_pop(0);
    return NULL;
}

static void incearca(void *(*f)(void *)) {
    pthread_t tid;
    void *r;
    pornit = cerut = 0;
    verifica(pthread_create(&tid, NULL, f, NULL), "pthread_create");
    while (!pornit) usleep(1000);
    verifica(pthread_cancel(tid), "pthread_cancel");
    cerut = 1;
    verifica(pthread_join(tid, &r), "pthread_join");
    printf("%s\n", r == PTHREAD_CANCELED ? "PTHREAD_CANCELED" : "terminat normal");
}

int main(void) {
    incearca(amanat);
    incearca(protejat);
    return 0;
}
// #endregion
