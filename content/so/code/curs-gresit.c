// #region solutie
#include <errno.h>
#include <semaphore.h>
#include <stdio.h>
#include <stdlib.h>
// Funcțiile sem_* întorc -1 și setează errno.
#define VERIF_SEM(apel) do { if ((apel) == -1) { perror(#apel); exit(EXIT_FAILURE); } } while (0)

sem_t mutex;

void reia(void)                  // mutex = 1
{
    int v;
    while (sem_trywait(&mutex) == 0)
        ;
    VERIF_SEM(sem_post(&mutex));
    VERIF_SEM(sem_getvalue(&mutex, &v));
    if (v != 1)
        exit(EXIT_FAILURE);
}

const char *trece(void)          // ar trece un wait făcut acum?
{
    if (sem_trywait(&mutex) == 0)
        return "trece";
    if (errno == EAGAIN)
        return "se blochează";
    perror("sem_trywait");
    exit(EXIT_FAILURE);
}

int main(void)
{
    VERIF_SEM(sem_init(&mutex, 0, 1));

    VERIF_SEM(sem_post(&mutex));             // A intră cu signal în loc de wait
    const char *b = trece(), *c = trece();
    printf("signal ... wait: A este înăuntru, B %s, C %s\n", b, c);

    reia();
    VERIF_SEM(sem_wait(&mutex));             // A intră corect
    printf("wait ... wait: la al doilea wait, A %s\n", trece());

    reia();
    VERIF_SEM(sem_wait(&mutex));             // A intră și iese fără signal
    printf("fără signal: A a ieșit, B %s\n", trece());

    reia();                                  // A intră fără wait
    printf("fără wait: A este înăuntru, B %s\n", trece());

    VERIF_SEM(sem_destroy(&mutex));
    return 0;
}
// #endregion
