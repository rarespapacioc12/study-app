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

sem_t rw_mutex, mutex;            // 1, 1
int read_count = 0;               // protejat de mutex
int a = 0, b = 0, repetari;       // datele; scriitorii păstrează a == b
int nepotriviri = 0;              // protejat de mutex

void *scriitor(void *v)
{
    for (int i = 0; i < repetari; i++) {
        VERIF_SEM(sem_wait(&rw_mutex));
        a++;
        b++;
        VERIF_SEM(sem_post(&rw_mutex));
    }
    return v;
}

void *cititor(void *v)
{
    for (int i = 0; i < repetari; i++) {
        VERIF_SEM(sem_wait(&mutex));
        if (++read_count == 1)              // primul cititor îi oprește pe scriitori
            VERIF_SEM(sem_wait(&rw_mutex));
        VERIF_SEM(sem_post(&mutex));

        int bine = (a == b);                // citirea, în paralel cu alți cititori

        VERIF_SEM(sem_wait(&mutex));
        nepotriviri += !bine;
        if (--read_count == 0)              // ultimul cititor îi lasă să intre
            VERIF_SEM(sem_post(&rw_mutex));
        VERIF_SEM(sem_post(&mutex));
    }
    return v;
}

int main(int argc, char **argv)
{
    int m = argc > 1 ? atoi(argv[1]) : 4, k = argc > 2 ? atoi(argv[2]) : 2;
    repetari = argc > 3 ? atoi(argv[3]) : 1000;
    if (m < 1 || k < 1 || m > 100 || k > 100 || repetari < 1) {
        fprintf(stderr, "utilizare: %s [cititori] [scriitori] [repetări]\n", argv[0]);
        return EXIT_FAILURE;
    }
    VERIF_SEM(sem_init(&rw_mutex, 0, 1));
    VERIF_SEM(sem_init(&mutex, 0, 1));
    pthread_t fire[m + k];
    for (int i = 0; i < m + k; i++)
        VERIF(pthread_create(&fire[i], NULL, i < m ? cititor : scriitor, NULL));
    for (int i = 0; i < m + k; i++)
        VERIF(pthread_join(fire[i], NULL));
    printf("a = %d, b = %d, nepotriviri = %d\n", a, b, nepotriviri);
    VERIF_SEM(sem_destroy(&mutex));
    VERIF_SEM(sem_destroy(&rw_mutex));
    return 0;
}
// #endregion
