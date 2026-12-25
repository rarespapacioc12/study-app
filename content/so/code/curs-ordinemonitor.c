// #region solutie
#include <errno.h>
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>

// Funcțiile pthread întorc codul erorii și nu setează errno.
#define VERIF(apel) do { int e = (apel); if (e) { errno = e; perror(#apel); exit(EXIT_FAILURE); } } while (0)

int done = 0;
pthread_mutex_t mtx = PTHREAD_MUTEX_INITIALIZER;   // ține locul monitorului
pthread_cond_t x = PTHREAD_COND_INITIALIZER;

void *f1(void *v)
{
    VERIF(pthread_mutex_lock(&mtx));
    printf("S1\n");
    done = 1;
    VERIF(pthread_cond_signal(&x));
    VERIF(pthread_mutex_unlock(&mtx));
    return v;
}

void *f2(void *v)
{
    VERIF(pthread_mutex_lock(&mtx));
    while (!done)
        VERIF(pthread_cond_wait(&x, &mtx));
    printf("S2\n");
    VERIF(pthread_mutex_unlock(&mtx));
    return v;
}

int main(void)
{
    pthread_t a, b;
    VERIF(pthread_create(&b, NULL, f2, NULL));
    VERIF(pthread_create(&a, NULL, f1, NULL));
    VERIF(pthread_join(a, NULL));
    VERIF(pthread_join(b, NULL));
    VERIF(pthread_cond_destroy(&x));
    VERIF(pthread_mutex_destroy(&mtx));
    return 0;
}
// #endregion
