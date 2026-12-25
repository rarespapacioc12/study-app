// #region solutie
#include <errno.h>
#include <pthread.h>
#include <sched.h>
#include <stdio.h>
#include <stdlib.h>

// Funcțiile pthread întorc codul erorii și nu setează errno.
#define VERIF(apel) do { int e = (apel); if (e) { errno = e; perror(#apel); exit(EXIT_FAILURE); } } while (0)

struct cerere {
    int timp, primit;
    pthread_cond_t cond;
    struct cerere *urm;
};

pthread_mutex_t mtx = PTHREAD_MUTEX_INITIALIZER;
int busy = 0, in_coada = 0;
struct cerere *coada = NULL;              // ordonată crescător după timp

void acquire(int timp)
{
    VERIF(pthread_mutex_lock(&mtx));
    if (busy) {                           // x.wait(timp)
        struct cerere eu = {.timp = timp, .primit = 0}, **p = &coada;
        VERIF(pthread_cond_init(&eu.cond, NULL));
        while (*p && (*p)->timp <= timp)  // la timpi egali, primul venit
            p = &(*p)->urm;
        eu.urm = *p;
        *p = &eu;
        in_coada++;
        while (!eu.primit)
            VERIF(pthread_cond_wait(&eu.cond, &mtx));
        VERIF(pthread_cond_destroy(&eu.cond));
    }
    busy = 1;
    VERIF(pthread_mutex_unlock(&mtx));
}

void release(void)
{
    VERIF(pthread_mutex_lock(&mtx));
    if (coada) {                          // x.signal(): resursa trece direct la primul din coadă
        struct cerere *p = coada;
        coada = p->urm;
        in_coada--;
        p->primit = 1;                    // busy rămâne 1, ca nimeni să nu se strecoare
        VERIF(pthread_cond_signal(&p->cond));
    } else {
        busy = 0;
    }
    VERIF(pthread_mutex_unlock(&mtx));
}

void *proces(void *v)
{
    int timp = *(int *)v;
    acquire(timp);
    printf("resursa merge la t = %d\n", timp);
    release();
    return NULL;
}

int main(int argc, char **argv)
{
    int implicit[] = {8, 3, 5}, n = argc > 1 ? argc - 1 : 3;
    int t[n];
    pthread_t fire[n];
    acquire(0);                           // main ține resursa până sosesc toate cererile
    for (int i = 0; i < n; i++) {
        t[i] = argc > 1 ? atoi(argv[i + 1]) : implicit[i];
        VERIF(pthread_create(&fire[i], NULL, proces, &t[i]));
    }
    for (int gata = 0; !gata; sched_yield()) {
        VERIF(pthread_mutex_lock(&mtx));
        gata = (in_coada == n);
        VERIF(pthread_mutex_unlock(&mtx));
    }
    release();
    for (int i = 0; i < n; i++)
        VERIF(pthread_join(fire[i], NULL));
    VERIF(pthread_mutex_destroy(&mtx));
    return 0;
}
// #endregion
