// #region solutie
#include <errno.h>
#include <pthread.h>
#include <semaphore.h>
#include <stdio.h>
#include <stdlib.h>

// Funcțiile pthread întorc codul erorii și nu setează errno.
#define VERIF(apel) do { int e = (apel); if (e) { errno = e; perror(#apel); exit(EXIT_FAILURE); } } while (0)
// Funcțiile sem_* întorc -1 și setează errno.
#define VERIF_SEM(apel) do { if ((apel) == -1) { perror(#apel); exit(EXIT_FAILURE); } } while (0)

sem_t synch;                     // 0: evenimentul „S1 s-a terminat” nu a avut loc

void *p1(void *v)
{
    printf("S1\n");
    VERIF_SEM(sem_post(&synch));
    return v;
}

void *p2(void *v)
{
    VERIF_SEM(sem_wait(&synch));
    printf("S2\n");
    return v;
}

int main(void)
{
    pthread_t a, b;
    VERIF_SEM(sem_init(&synch, 0, 0));
    VERIF(pthread_create(&b, NULL, p2, NULL));   // P2 pornește primul, intenționat
    VERIF(pthread_create(&a, NULL, p1, NULL));
    VERIF(pthread_join(a, NULL));
    VERIF(pthread_join(b, NULL));
    VERIF_SEM(sem_destroy(&synch));
    return 0;
}
// #endregion
