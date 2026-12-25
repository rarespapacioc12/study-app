// #region solutie
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define NUM_THREADS 5

static void verifica(int cod, const char *ce) /* functiile pthread intorc codul de eroare */
{
    if (cod != 0) {
        fprintf(stderr, "%s: %s\n", ce, strerror(cod));
        exit(1);
    }
}

static void *runner(void *param)
{
    /* ... munca firului ... */
    return param;
}

int main(void)
{
    pthread_t tid[NUM_THREADS];
    pthread_attr_t attr;
    int scope;

    verifica(pthread_attr_init(&attr), "pthread_attr_init");
    verifica(pthread_attr_getscope(&attr, &scope), "pthread_attr_getscope");
    printf("implicit: %s\n", scope == PTHREAD_SCOPE_PROCESS ? "PTHREAD_SCOPE_PROCESS"
                             : scope == PTHREAD_SCOPE_SYSTEM ? "PTHREAD_SCOPE_SYSTEM" : "necunoscut");

    int cod = pthread_attr_setscope(&attr, PTHREAD_SCOPE_PROCESS);
    printf("PTHREAD_SCOPE_PROCESS: %s\n", cod == 0 ? "acceptat" : strerror(cod));
    verifica(pthread_attr_setscope(&attr, PTHREAD_SCOPE_SYSTEM), "pthread_attr_setscope");
    printf("PTHREAD_SCOPE_SYSTEM: acceptat\n");

    for (int i = 0; i < NUM_THREADS; i++)
        verifica(pthread_create(&tid[i], &attr, runner, NULL), "pthread_create");
    for (int i = 0; i < NUM_THREADS; i++)
        verifica(pthread_join(tid[i], NULL), "pthread_join");
    verifica(pthread_attr_destroy(&attr), "pthread_attr_destroy");
    printf("%d fire terminate\n", NUM_THREADS);
    return 0;
}
// #endregion
