// #region solutie
#include <errno.h>
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>

// Funcțiile pthread întorc codul erorii și nu setează errno.
#define VERIF(apel) do { int e = (apel); if (e) { errno = e; perror(#apel); exit(EXIT_FAILURE); } } while (0)

int n, repetari, turn = 0;
pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
pthread_cond_t *condVars;                      // câte una pentru fiecare fir

void doWork(int nr)
{
    VERIF(pthread_mutex_lock(&lock));
    while (nr != turn)                         // în curs este if; while rezistă la treziri false
        VERIF(pthread_cond_wait(&condVars[nr], &lock));
    printf("%d ", nr);                         // lucrul propriu-zis
    turn = (turn + 1) % n;
    VERIF(pthread_cond_signal(&condVars[turn]));   // îl trezim exact pe următorul
    VERIF(pthread_mutex_unlock(&lock));
}

void *fir(void *v)
{
    for (int r = 0; r < repetari; r++)
        doWork(*(int *)v);
    return NULL;
}

int main(int argc, char **argv)
{
    n = argc > 1 ? atoi(argv[1]) : 5;
    repetari = argc > 2 ? atoi(argv[2]) : 2;
    if (n < 1 || n > 100 || repetari < 1) {
        fprintf(stderr, "utilizare: %s [fire] [runde]\n", argv[0]);
        return EXIT_FAILURE;
    }
    pthread_t f[n];
    int id[n];
    if (!(condVars = malloc(n * sizeof *condVars))) {
        perror("malloc");
        return EXIT_FAILURE;
    }
    for (int i = 0; i < n; i++)
        VERIF(pthread_cond_init(&condVars[i], NULL));
    for (int i = n - 1; i >= 0; i--) {         // le pornim intenționat în ordine inversă
        id[i] = i;
        VERIF(pthread_create(&f[i], NULL, fir, &id[i]));
    }
    for (int i = 0; i < n; i++)
        VERIF(pthread_join(f[i], NULL));
    printf("\n");
    for (int i = 0; i < n; i++)
        VERIF(pthread_cond_destroy(&condVars[i]));
    free(condVars);
    VERIF(pthread_mutex_destroy(&lock));
    return 0;
}
// #endregion
