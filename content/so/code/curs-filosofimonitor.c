// #region solutie
#include <errno.h>
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>

// Funcțiile pthread întorc codul erorii și nu setează errno.
#define VERIF(apel) do { int e = (apel); if (e) { errno = e; perror(#apel); exit(EXIT_FAILURE); } } while (0)

#define N 5
enum { THINKING, HUNGRY, EATING } state[N];        // toți pornesc din THINKING (0)
pthread_mutex_t mtx = PTHREAD_MUTEX_INITIALIZER;   // excluderea mutuală din monitor
pthread_cond_t self[N];
int mese[N], greseli = 0, repetari;

void test(int i)                                   // apelată numai cu mtx luat
{
    if (state[(i + 4) % N] != EATING && state[i] == HUNGRY && state[(i + 1) % N] != EATING) {
        state[i] = EATING;
        VERIF(pthread_cond_signal(&self[i]));
    }
}

void pickup(int i)
{
    VERIF(pthread_mutex_lock(&mtx));
    state[i] = HUNGRY;
    test(i);
    while (state[i] != EATING)                     // în monitorul din curs ajunge if
        VERIF(pthread_cond_wait(&self[i], &mtx));
    if (state[(i + 4) % N] == EATING || state[(i + 1) % N] == EATING)
        greseli++;
    VERIF(pthread_mutex_unlock(&mtx));
}

void putdown(int i)
{
    VERIF(pthread_mutex_lock(&mtx));
    state[i] = THINKING;
    test((i + 4) % N);                             // poate un vecin aștepta după mine
    test((i + 1) % N);
    VERIF(pthread_mutex_unlock(&mtx));
}

void *filosof(void *v)
{
    int i = *(int *)v;
    for (int r = 0; r < repetari; r++) {
        pickup(i);
        mese[i]++;                                 // mănâncă
        putdown(i);
    }
    return NULL;
}

int main(int argc, char **argv)
{
    repetari = argc > 1 ? atoi(argv[1]) : 1000;
    if (repetari < 1) {
        fprintf(stderr, "utilizare: %s [repetări]\n", argv[0]);
        return EXIT_FAILURE;
    }
    pthread_t f[N];
    int id[N], total = 0;
    for (int i = 0; i < N; i++)
        VERIF(pthread_cond_init(&self[i], NULL));
    for (int i = 0; i < N; i++) {
        id[i] = i;
        VERIF(pthread_create(&f[i], NULL, filosof, &id[i]));
    }
    for (int i = 0; i < N; i++) {
        VERIF(pthread_join(f[i], NULL));
        total += mese[i];
    }
    printf("mese servite: %d, vecini care au mâncat simultan: %d\n", total, greseli);
    for (int i = 0; i < N; i++)
        VERIF(pthread_cond_destroy(&self[i]));
    VERIF(pthread_mutex_destroy(&mtx));
    return 0;
}
// #endregion
