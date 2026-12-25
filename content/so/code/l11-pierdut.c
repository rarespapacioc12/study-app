// #region solutie
#include <errno.h>
#include <pthread.h>
#include <semaphore.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

// Funcțiile pthread întorc codul erorii și nu setează errno.
#define VERIF(apel) do { int e = (apel); if (e) { errno = e; perror(#apel); exit(EXIT_FAILURE); } } while (0)
// Funcțiile sem_* întorc -1 și setează errno.
#define VERIF_SEM(apel) do { if ((apel) == -1) { perror(#apel); exit(EXIT_FAILURE); } } while (0)

int main(void)
{
    pthread_mutex_t mtx = PTHREAD_MUTEX_INITIALIZER;
    pthread_cond_t cond = PTHREAD_COND_INITIALIZER;
    sem_t sem;
    int ready = 0, rez = 0;

    VERIF_SEM(sem_init(&sem, 0, 0));
    VERIF_SEM(sem_post(&sem));                      // nimeni nu așteaptă, dar contorul devine 1
    VERIF_SEM(sem_wait(&sem));
    printf("semafor: post înainte de wait, wait trece\n");

    VERIF(pthread_cond_signal(&cond));              // nimeni nu așteaptă: semnalul se pierde
    struct timespec t;
    if (clock_gettime(CLOCK_REALTIME, &t) == -1) {
        perror("clock_gettime");
        return EXIT_FAILURE;
    }
    t.tv_nsec += 50 * 1000 * 1000;                  // cel mult 50 ms, ca să nu rămânem blocați
    if (t.tv_nsec >= 1000000000) {
        t.tv_sec++;
        t.tv_nsec -= 1000000000;
    }
    VERIF(pthread_mutex_lock(&mtx));
    while (rez == 0)                                // o trezire falsă întoarce 0
        rez = pthread_cond_timedwait(&cond, &mtx, &t);
    VERIF(pthread_mutex_unlock(&mtx));
    printf("cond fără variabilă de stare: %s\n", rez == ETIMEDOUT ? "semnalul s-a pierdut" : "eroare");

    VERIF(pthread_mutex_lock(&mtx));
    ready = 1;                                      // starea păstrează evenimentul
    VERIF(pthread_cond_signal(&cond));
    VERIF(pthread_mutex_unlock(&mtx));
    VERIF(pthread_mutex_lock(&mtx));
    while (!ready)
        VERIF(pthread_cond_wait(&cond, &mtx));
    VERIF(pthread_mutex_unlock(&mtx));
    printf("cond cu ready: nu mai așteaptă\n");

    VERIF_SEM(sem_destroy(&sem));
    VERIF(pthread_cond_destroy(&cond));
    VERIF(pthread_mutex_destroy(&mtx));
    return 0;
}
// #endregion
