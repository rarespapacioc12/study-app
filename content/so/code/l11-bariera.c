// #region solutie
#include <errno.h>
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>

// Funcțiile pthread întorc codul erorii și nu setează errno.
#define VERIF(apel) do { int e = (apel); if (e) { errno = e; perror(#apel); exit(EXIT_FAILURE); } } while (0)

int total, ajunse;
unsigned runda;             // crește la fiecare deschidere a barierei
pthread_mutex_t mtx = PTHREAD_MUTEX_INITIALIZER;
pthread_cond_t cond = PTHREAD_COND_INITIALIZER;
int repetari;

void barrier_point(void)
{
    VERIF(pthread_mutex_lock(&mtx));
    unsigned mea = runda;
    if (++ajunse == total) {
        ajunse = 0;         // pregătită pentru runda următoare
        runda++;
        VERIF(pthread_cond_broadcast(&cond));
    } else {
        while (mea == runda)   // rezistă la treziri false și la refolosire
            VERIF(pthread_cond_wait(&cond, &mtx));
    }
    VERIF(pthread_mutex_unlock(&mtx));
}

void *tfun(void *v)
{
    int tid = *(int *)v;
    for (int r = 0; r < repetari; r++) {
        printf("%d reached the barrier\n", tid);
        barrier_point();
        printf("%d passed the barrier\n", tid);
    }
    return NULL;
}

int main(int argc, char **argv)
{
    total = argc > 1 ? atoi(argv[1]) : 5;
    repetari = argc > 2 ? atoi(argv[2]) : 1;
    if (total < 1 || total > 1000 || repetari < 1) {
        fprintf(stderr, "utilizare: %s [fire] [repetări]\n", argv[0]);
        return EXIT_FAILURE;
    }
    printf("NTHRS=%d\n", total);
    pthread_t fire[total];
    int id[total];
    for (int i = 0; i < total; i++) {
        id[i] = i;
        VERIF(pthread_create(&fire[i], NULL, tfun, &id[i]));
    }
    for (int i = 0; i < total; i++)
        VERIF(pthread_join(fire[i], NULL));
    VERIF(pthread_cond_destroy(&cond));
    VERIF(pthread_mutex_destroy(&mtx));
    return 0;
}
// #endregion
