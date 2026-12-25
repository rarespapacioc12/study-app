// #region solutie
#include <errno.h>
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>

// Funcțiile pthread întorc codul erorii și nu setează errno.
#define VERIF(apel) do { int e = (apel); if (e) { errno = e; perror(#apel); exit(EXIT_FAILURE); } } while (0)

#define CONTURI 3
pthread_mutex_t mtx[CONTURI];               // resursa cu numărul i
int sold[CONTURI] = {1000, 1000, 1000}, repetari;

void transfer(int din, int in, int suma)
{
    int mic = din < in ? din : in, mare = din < in ? in : din;
    VERIF(pthread_mutex_lock(&mtx[mic]));   // mereu crescător, oricare ar fi sensul transferului
    VERIF(pthread_mutex_lock(&mtx[mare]));
    sold[din] -= suma;
    sold[in] += suma;
    VERIF(pthread_mutex_unlock(&mtx[mare]));
    VERIF(pthread_mutex_unlock(&mtx[mic]));
}

void *fir(void *v)
{
    int i = *(int *)v;
    for (int r = 0; r < repetari; r++)
        transfer((i + r) % CONTURI, (i + r + 1 + i % 2) % CONTURI, 1);   // în toate sensurile
    return NULL;
}

int main(int argc, char **argv)
{
    int n = argc > 1 ? atoi(argv[1]) : 4;
    repetari = argc > 2 ? atoi(argv[2]) : 10000;
    if (n < 1 || n > 100 || repetari < 1) {
        fprintf(stderr, "utilizare: %s [fire] [transferuri]\n", argv[0]);
        return EXIT_FAILURE;
    }
    pthread_t f[n];
    int id[n];
    for (int i = 0; i < CONTURI; i++)
        VERIF(pthread_mutex_init(&mtx[i], NULL));
    for (int i = 0; i < n; i++) {
        id[i] = i;
        VERIF(pthread_create(&f[i], NULL, fir, &id[i]));
    }
    for (int i = 0; i < n; i++)
        VERIF(pthread_join(f[i], NULL));
    printf("total = %d\n", sold[0] + sold[1] + sold[2]);
    for (int i = 0; i < CONTURI; i++)
        VERIF(pthread_mutex_destroy(&mtx[i]));
    return 0;
}
// #endregion
