// #region solutie
#include <errno.h>
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

#define MAX_RESOURCES 5

// Funcțiile pthread întorc codul erorii și nu setează errno.
#define VERIF(apel) do { int e = (apel); if (e) { errno = e; perror(#apel); exit(EXIT_FAILURE); } } while (0)

int available_resources = MAX_RESOURCES;
pthread_mutex_t mtx = PTHREAD_MUTEX_INITIALIZER;

int decrease_count(int count)
{
    int rez = -1;
    VERIF(pthread_mutex_lock(&mtx));
    if (count > 0 && available_resources >= count) {   // testul și scăderea, sub același lock
        available_resources -= count;
        printf("Got %d resources %d remaining\n", count, available_resources);
        rez = 0;
    }
    VERIF(pthread_mutex_unlock(&mtx));                 // un singur unlock, pe toate drumurile
    return rez;
}

int increase_count(int count)
{
    int rez = -1;
    VERIF(pthread_mutex_lock(&mtx));
    if (count > 0 && available_resources + count <= MAX_RESOURCES) {
        available_resources += count;
        printf("Released %d resources %d remaining\n", count, available_resources);
        rez = 0;
    }
    VERIF(pthread_mutex_unlock(&mtx));
    return rez;
}

void *consumator(void *v)
{
    int count = *(int *)v;
    while (decrease_count(count) == -1)
        usleep(1000);                                  // nu sunt destule: mai încearcă
    usleep(1000);                                      // folosește resursele
    if (increase_count(count) == -1) {
        fprintf(stderr, "prea multe resurse eliberate\n");
        exit(EXIT_FAILURE);
    }
    return NULL;
}

int main(int argc, char **argv)
{
    int implicit[] = {2, 2, 1, 3, 2}, n = argc > 1 ? argc - 1 : 5;
    int *cereri = malloc(n * sizeof *cereri);
    pthread_t *fire = malloc(n * sizeof *fire);
    if (!cereri || !fire) {
        perror("malloc");
        return EXIT_FAILURE;
    }
    for (int i = 0; i < n; i++) {
        cereri[i] = argc > 1 ? atoi(argv[i + 1]) : implicit[i];
        if (cereri[i] < 1 || cereri[i] > MAX_RESOURCES) {   // o cerere peste maxim nu s-ar termina niciodată
            fprintf(stderr, "cerere invalidă: trebuie între 1 și %d\n", MAX_RESOURCES);
            return EXIT_FAILURE;
        }
    }
    printf("MAX_RESOURCES=%d\n", MAX_RESOURCES);
    for (int i = 0; i < n; i++)
        VERIF(pthread_create(&fire[i], NULL, consumator, &cereri[i]));
    for (int i = 0; i < n; i++)
        VERIF(pthread_join(fire[i], NULL));
    VERIF(pthread_mutex_destroy(&mtx));
    free(fire);
    free(cereri);
    return 0;
}
// #endregion
