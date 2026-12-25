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

#define N 5
sem_t chopstick[N];
pthread_barrier_t toti;
int blocat[N], mese[N], repetari;

void intalnire(void)
{
    int e = pthread_barrier_wait(&toti);
    if (e != PTHREAD_BARRIER_SERIAL_THREAD)
        VERIF(e);
}

// Algoritmul din curs, cu intercalarea rea forțată: toți iau întâi bețișorul i.
void *naiv(void *v)
{
    int i = *(int *)v, j = (i + 1) % N;
    struct timespec t;
    VERIF_SEM(sem_wait(&chopstick[i]));
    intalnire();
    if (clock_gettime(CLOCK_REALTIME, &t) == -1) {
        perror("clock_gettime");
        exit(EXIT_FAILURE);
    }
    t.tv_sec += 1;                                 // sem_wait ar aștepta la nesfârșit
    if (sem_timedwait(&chopstick[j], &t) == -1) {
        if (errno != ETIMEDOUT) {
            perror("sem_timedwait");
            exit(EXIT_FAILURE);
        }
        blocat[i] = 1;
    } else {
        VERIF_SEM(sem_post(&chopstick[j]));
    }
    intalnire();                                   // nimeni nu lasă bețișorul până nu au renunțat toți
    VERIF_SEM(sem_post(&chopstick[i]));
    return NULL;
}

// Corectat: fiecare ia întâi bețișorul cu număr mai mic.
void *ordonat(void *v)
{
    int i = *(int *)v, j = (i + 1) % N;
    int intai = i < j ? i : j, apoi = i < j ? j : i;   // se schimbă doar la filosoful 4
    for (int r = 0; r < repetari; r++) {
        VERIF_SEM(sem_wait(&chopstick[intai]));
        VERIF_SEM(sem_wait(&chopstick[apoi]));
        mese[i]++;                                 // mănâncă
        VERIF_SEM(sem_post(&chopstick[apoi]));
        VERIF_SEM(sem_post(&chopstick[intai]));
    }
    return NULL;
}

int main(int argc, char **argv)
{
    int e_naiv = argc > 1 && !strcmp(argv[1], "naiv");
    repetari = argc > 2 ? atoi(argv[2]) : 1000;
    if (argc < 2 || (!e_naiv && strcmp(argv[1], "ordonat")) || repetari < 1) {
        fprintf(stderr, "utilizare: %s naiv|ordonat [repetări]\n", argv[0]);
        return EXIT_FAILURE;
    }
    pthread_t f[N];
    int id[N], blocati = 0, total = 0;
    VERIF(pthread_barrier_init(&toti, NULL, N));
    for (int i = 0; i < N; i++)
        VERIF_SEM(sem_init(&chopstick[i], 0, 1));
    for (int i = 0; i < N; i++) {
        id[i] = i;
        VERIF(pthread_create(&f[i], NULL, e_naiv ? naiv : ordonat, &id[i]));
    }
    for (int i = 0; i < N; i++) {
        VERIF(pthread_join(f[i], NULL));
        blocati += blocat[i];
        total += mese[i];
    }
    if (e_naiv)
        printf("filosofi blocați: %d din %d\n", blocati, N);
    else
        printf("mese servite: %d\n", total);
    for (int i = 0; i < N; i++)
        VERIF_SEM(sem_destroy(&chopstick[i]));
    VERIF(pthread_barrier_destroy(&toti));
    return 0;
}
// #endregion
