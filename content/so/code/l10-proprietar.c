// #region solutie
#include <errno.h>
#include <pthread.h>
#include <semaphore.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

// Funcțiile pthread întorc codul erorii și nu setează errno.
#define VERIF(apel) do { int e = (apel); if (e) { errno = e; perror(#apel); exit(EXIT_FAILURE); } } while (0)
// Funcțiile sem_* întorc -1 și setează errno.
#define VERIF_SEM(apel) do { if ((apel) == -1) { perror(#apel); exit(EXIT_FAILURE); } } while (0)

pthread_mutex_t mtx;
sem_t sem;

void *alt_fir(void *v)
{
    int e = pthread_mutex_unlock(&mtx);    // mutexul este al firului main
    printf("mutex, unlock din alt fir: %s\n", e == EPERM ? "refuzat (EPERM)" : strerror(e));
    VERIF_SEM(sem_post(&sem));             // la semafor este permis
    printf("semafor, sem_post din alt fir: reușit\n");
    return v;
}

int main(void)
{
    pthread_mutexattr_t attr;
    VERIF(pthread_mutexattr_init(&attr));
    // Cu tipul implicit, unlock din alt fir are comportament nedefinit. ERRORCHECK îl raportează.
    VERIF(pthread_mutexattr_settype(&attr, PTHREAD_MUTEX_ERRORCHECK));
    VERIF(pthread_mutex_init(&mtx, &attr));
    VERIF_SEM(sem_init(&sem, 0, 1));

    VERIF(pthread_mutex_lock(&mtx));
    VERIF_SEM(sem_wait(&sem));
    pthread_t fir;
    VERIF(pthread_create(&fir, NULL, alt_fir, NULL));
    VERIF(pthread_join(fir, NULL));
    VERIF_SEM(sem_wait(&sem));             // trece: celălalt fir a făcut sem_post
    VERIF(pthread_mutex_unlock(&mtx));

    int val;
    VERIF_SEM(sem_post(&sem));
    VERIF_SEM(sem_post(&sem));             // un post în plus nu este oprit la 1
    VERIF_SEM(sem_getvalue(&sem, &val));
    printf("semafor pornit de la 1, după un sem_post în plus: %d\n", val);

    VERIF_SEM(sem_destroy(&sem));
    VERIF(pthread_mutex_destroy(&mtx));
    VERIF(pthread_mutexattr_destroy(&attr));
    return 0;
}
// #endregion
