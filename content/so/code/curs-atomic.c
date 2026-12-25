// #region solutie
#include <errno.h>
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#include <stdlib.h>

// Funcțiile pthread întorc codul erorii și nu setează errno.
#define VERIF(apel) do { int e = (apel); if (e) { errno = e; perror(#apel); exit(EXIT_FAILURE); } } while (0)

atomic_int counter;               // echivalentul lui atomic_t, în C standard

void *incrementeaza(void *v)
{
    for (int i = 0; i < 100000; i++)
        atomic_fetch_add(&counter, 1);
    return v;
}

int main(void)
{
    atomic_store(&counter, 5);        // atomic_set(&counter, 5)
    atomic_fetch_add(&counter, 10);   // atomic_add(10, &counter)
    atomic_fetch_sub(&counter, 4);    // atomic_sub(4, &counter)
    atomic_fetch_add(&counter, 1);    // atomic_inc(&counter)
    int value = atomic_load(&counter);
    printf("value = %d\n", value);

    pthread_t fire[4];
    for (int i = 0; i < 4; i++)
        VERIF(pthread_create(&fire[i], NULL, incrementeaza, NULL));
    for (int i = 0; i < 4; i++)
        VERIF(pthread_join(fire[i], NULL));
    printf("după 4 fire: %d\n", atomic_load(&counter));
    return 0;
}
// #endregion
