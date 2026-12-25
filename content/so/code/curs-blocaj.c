// #region solutie
#include <errno.h>
#include <pthread.h>
#include <semaphore.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

// Funcțiile pthread întorc codul erorii și nu setează errno.
#define VERIF(apel) do { int e = (apel); if (e) { errno = e; perror(#apel); exit(EXIT_FAILURE); } } while (0)
// Funcțiile sem_* întorc -1 și setează errno.
#define VERIF_SEM(apel) do { if ((apel) == -1) { perror(#apel); exit(EXIT_FAILURE); } } while (0)

sem_t S, Q;
pthread_barrier_t amandoua;
int invers, blocat[2];

void intalnire(void)
{
    int e = pthread_barrier_wait(&amandoua);
    if (e != PTHREAD_BARRIER_SERIAL_THREAD)
        VERIF(e);
}

void *proces(void *v)
{
    int eu = *(int *)v;
    sem_t *a = &S, *b = &Q;
    if (invers && eu == 1) {                     // P1 cere în ordine inversă
        a = &Q;
        b = &S;
    }
    VERIF_SEM(sem_wait(a));
    if (invers) {
        intalnire();                             // forțăm intercalarea rea: fiecare are deja primul semafor
        struct timespec t;
        if (clock_gettime(CLOCK_REALTIME, &t) == -1) {
            perror("clock_gettime");
            exit(EXIT_FAILURE);
        }
        t.tv_sec += 1;                           // sem_wait ar aștepta la nesfârșit; noi ne oprim după 1 s
        if (sem_timedwait(b, &t) == -1) {
            if (errno != ETIMEDOUT) {
                perror("sem_timedwait");
                exit(EXIT_FAILURE);
            }
            blocat[eu] = 1;
        }
        intalnire();                             // nimeni nu eliberează până nu au renunțat amândoi
    } else {
        VERIF_SEM(sem_wait(b));
    }
    if (!blocat[eu])
        VERIF_SEM(sem_post(b));
    VERIF_SEM(sem_post(a));
    return NULL;
}

int main(int argc, char **argv)
{
    if (argc != 2 || (strcmp(argv[1], "invers") && strcmp(argv[1], "ordine"))) {
        fprintf(stderr, "utilizare: %s invers|ordine\n", argv[0]);
        return EXIT_FAILURE;
    }
    invers = !strcmp(argv[1], "invers");
    VERIF_SEM(sem_init(&S, 0, 1));
    VERIF_SEM(sem_init(&Q, 0, 1));
    VERIF(pthread_barrier_init(&amandoua, NULL, 2));
    pthread_t p[2];
    int id[2] = {0, 1};
    for (int i = 0; i < 2; i++)
        VERIF(pthread_create(&p[i], NULL, proces, &id[i]));
    for (int i = 0; i < 2; i++)
        VERIF(pthread_join(p[i], NULL));
    puts(blocat[0] && blocat[1] ? "deadlock: P0 ține S și așteaptă Q, P1 ține Q și așteaptă S" : "ambele procese au terminat");
    VERIF(pthread_barrier_destroy(&amandoua));
    VERIF_SEM(sem_destroy(&Q));
    VERIF_SEM(sem_destroy(&S));
    return 0;
}
// #endregion
