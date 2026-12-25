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

#define GATA (-1)                 // element special: consumatorul se oprește

int *buffer, n, in = 0, out = 0, cate = 0, maxim = 0;
sem_t mutex, full, empty;         // 1, 0, n
int elemente;                     // câte produce fiecare producător
long suma = 0, consumate = 0;

void pune(int x)
{
    VERIF_SEM(sem_wait(&empty));  // întâi locul liber, apoi mutexul
    VERIF_SEM(sem_wait(&mutex));
    buffer[in] = x;
    in = (in + 1) % n;
    if (++cate > maxim)
        maxim = cate;
    VERIF_SEM(sem_post(&mutex));
    VERIF_SEM(sem_post(&full));
}

int ia(void)
{
    VERIF_SEM(sem_wait(&full));
    VERIF_SEM(sem_wait(&mutex));
    int x = buffer[out];
    out = (out + 1) % n;
    cate--;
    if (x != GATA) {
        suma += x;
        consumate++;
    }
    VERIF_SEM(sem_post(&mutex));
    VERIF_SEM(sem_post(&empty));
    return x;
}

void *producator(void *v) { for (int i = 1; i <= elemente; i++) pune(i); return v; }
void *consumator(void *v) { while (ia() != GATA) ; return v; }

int main(int argc, char **argv)
{
    int p = 0, c = 0;
    if (argc == 5) {
        n = atoi(argv[1]);
        p = atoi(argv[2]);
        c = atoi(argv[3]);
        elemente = atoi(argv[4]);
    }
    if (n < 1 || p < 1 || c < 1 || p > 100 || c > 100 || elemente < 1) {
        fprintf(stderr, "utilizare: %s n producători consumatori elemente\n", argv[0]);
        return EXIT_FAILURE;
    }
    if (!(buffer = malloc(n * sizeof *buffer))) {
        perror("malloc");
        return EXIT_FAILURE;
    }
    VERIF_SEM(sem_init(&mutex, 0, 1));
    VERIF_SEM(sem_init(&full, 0, 0));
    VERIF_SEM(sem_init(&empty, 0, n));
    pthread_t fp[p], fc[c];
    for (int i = 0; i < p; i++)
        VERIF(pthread_create(&fp[i], NULL, producator, NULL));
    for (int i = 0; i < c; i++)
        VERIF(pthread_create(&fc[i], NULL, consumator, NULL));
    for (int i = 0; i < p; i++)
        VERIF(pthread_join(fp[i], NULL));
    for (int i = 0; i < c; i++)
        pune(GATA);               // câte unul pentru fiecare consumator
    for (int i = 0; i < c; i++)
        VERIF(pthread_join(fc[i], NULL));
    printf("consumate = %ld, suma = %ld, maxim în buffer = %d\n", consumate, suma, maxim);
    VERIF_SEM(sem_destroy(&empty));
    VERIF_SEM(sem_destroy(&full));
    VERIF_SEM(sem_destroy(&mutex));
    free(buffer);
    return 0;
}
// #endregion
