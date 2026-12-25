// #region solutie
#define _GNU_SOURCE
#include <errno.h>
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <unistd.h>

// Funcțiile pthread întorc codul erorii și nu setează errno.
#define VERIF(apel) do { int e = (apel); if (e) { errno = e; perror(#apel); exit(EXIT_FAILURE); } } while (0)

int a = 0, ramasi;                  // ramasi = scriitori care nu au scris încă
pthread_rwlock_t rw;

void *cititor(void *v)
{
    int id = *(int *)v;
    for (int gata = 0; !gata; ) {   // citește întruna: cititorii se suprapun mereu
        VERIF(pthread_rwlock_rdlock(&rw));
        printf("Cititorul %d: a = %d\n", id, a);
        gata = (ramasi == 0);
        usleep(1000);
        VERIF(pthread_rwlock_unlock(&rw));
    }
    return NULL;
}

void *scriitor(void *v)
{
    int id = *(int *)v;
    VERIF(pthread_rwlock_wrlock(&rw));
    a = id;
    ramasi--;
    printf("Scriitorul %d: a = %d\n", id, a);
    VERIF(pthread_rwlock_unlock(&rw));
    return NULL;
}

int main(int argc, char **argv)
{
    int m = argc == 3 ? atoi(argv[1]) : 0, k = argc == 3 ? atoi(argv[2]) : 0;
    if (m < 1 || k < 1 || m > 1000 || k > 1000) {
        fprintf(stderr, "utilizare: %s M K (cititori, scriitori)\n", argv[0]);
        return EXIT_FAILURE;
    }
    srand(time(NULL));
    ramasi = k;

    pthread_rwlockattr_t attr;      // singura schimbare față de programul anterior
    VERIF(pthread_rwlockattr_init(&attr));
    VERIF(pthread_rwlockattr_setkind_np(&attr, PTHREAD_RWLOCK_PREFER_WRITER_NONRECURSIVE_NP));
    VERIF(pthread_rwlock_init(&rw, &attr));
    VERIF(pthread_rwlockattr_destroy(&attr));

    pthread_t fire[m + k];
    int id[m + k], cit = 0, scr = 0;
    for (int i = 0; i < m + k; i++) {
        int e_cititor = rand() % (m + k - i) < m - cit;
        id[i] = e_cititor ? ++cit : ++scr;
        VERIF(pthread_create(&fire[i], NULL, e_cititor ? cititor : scriitor, &id[i]));
        usleep(rand() % 5 * 1000);
    }
    for (int i = 0; i < m + k; i++)
        VERIF(pthread_join(fire[i], NULL));
    printf("final: a = %d\n", a);
    VERIF(pthread_rwlock_destroy(&rw));
    return 0;
}
// #endregion
