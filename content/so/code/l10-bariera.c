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

int total, ajunse;          // ajunse este protejat de mtx
pthread_mutex_t mtx;
sem_t poarta;               // pornește de la 0: cine face wait se oprește

void init(int n)
{
    total = n;
    ajunse = 0;
    VERIF(pthread_mutex_init(&mtx, NULL));
    VERIF_SEM(sem_init(&poarta, 0, 0));
}

void barrier_point(void)
{
    VERIF(pthread_mutex_lock(&mtx));
    int ultimul = (++ajunse == total);
    VERIF(pthread_mutex_unlock(&mtx));     // eliberăm înainte de sem_wait
    if (ultimul)
        for (int i = 0; i < total - 1; i++)
            VERIF_SEM(sem_post(&poarta));  // câte o permisiune pentru fiecare fir oprit
    else
        VERIF_SEM(sem_wait(&poarta));
}

void *tfun(void *v)
{
    int *tid = (int *)v;
    printf("%d reached the barrier\n", *tid);
    barrier_point();
    printf("%d passed the barrier\n", *tid);
    free(tid);
    return NULL;
}

int main(int argc, char **argv)
{
    int n = argc > 1 ? atoi(argv[1]) : 5;
    if (n < 1 || n > 1000) {
        fprintf(stderr, "utilizare: %s [fire, între 1 și 1000]\n", argv[0]);
        return EXIT_FAILURE;
    }
    printf("NTHRS=%d\n", n);
    init(n);
    pthread_t fire[n];
    for (int i = 0; i < n; i++) {
        int *tid = malloc(sizeof *tid);    // fiecare fir primește propria copie
        if (!tid) {
            perror("malloc");
            return EXIT_FAILURE;
        }
        *tid = i;
        VERIF(pthread_create(&fire[i], NULL, tfun, tid));
    }
    for (int i = 0; i < n; i++)
        VERIF(pthread_join(fire[i], NULL));
    VERIF_SEM(sem_destroy(&poarta));
    VERIF(pthread_mutex_destroy(&mtx));
    return 0;
}
// #endregion
