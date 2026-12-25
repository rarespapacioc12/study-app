// #region solutie
#include <errno.h>
#include <pthread.h>
#include <sched.h>
#include <stdio.h>
#include <stdlib.h>

// Funcțiile pthread întorc codul erorii și nu setează errno.
#define VERIF(apel) do { int e = (apel); if (e) { errno = e; perror(#apel); exit(EXIT_FAILURE); } } while (0)

pthread_mutex_t first_mutex = PTHREAD_MUTEX_INITIALIZER, second_mutex = PTHREAD_MUTEX_INITIALIZER;
int lucrate = 0, repetari;

void ia_ambele(pthread_mutex_t *a, pthread_mutex_t *b)
{
    for (;;) {
        VERIF(pthread_mutex_lock(a));
        int e = pthread_mutex_trylock(b);
        if (e == 0)
            return;                         // le avem pe amândouă
        if (e != EBUSY)
            VERIF(e);
        VERIF(pthread_mutex_unlock(a));     // nu așteptăm ținând ceva: cedăm ce avem
        sched_yield();
    }
}

void *lucreaza(void *v)
{
    int invers = *(int *)v;                 // al doilea fir le ia în ordine inversă
    for (int i = 0; i < repetari; i++) {
        if (invers)
            ia_ambele(&second_mutex, &first_mutex);
        else
            ia_ambele(&first_mutex, &second_mutex);
        lucrate++;
        VERIF(pthread_mutex_unlock(&second_mutex));
        VERIF(pthread_mutex_unlock(&first_mutex));
    }
    return NULL;
}

int main(int argc, char **argv)
{
    repetari = argc > 1 ? atoi(argv[1]) : 10000;
    if (repetari < 1) {
        fprintf(stderr, "utilizare: %s [repetări]\n", argv[0]);
        return EXIT_FAILURE;
    }
    pthread_t f[2];
    int invers[2] = {0, 1};
    for (int i = 0; i < 2; i++)
        VERIF(pthread_create(&f[i], NULL, lucreaza, &invers[i]));
    for (int i = 0; i < 2; i++)
        VERIF(pthread_join(f[i], NULL));
    printf("lucrate = %d\n", lucrate);
    VERIF(pthread_mutex_destroy(&second_mutex));
    VERIF(pthread_mutex_destroy(&first_mutex));
    return 0;
}
// #endregion
