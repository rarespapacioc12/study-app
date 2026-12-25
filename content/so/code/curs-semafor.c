// #region solutie
#include <errno.h>
#include <pthread.h>
#include <sched.h>
#include <stdio.h>
#include <stdlib.h>

// Funcțiile pthread întorc codul erorii și nu setează errno.
#define VERIF(apel) do { int e = (apel); if (e) { errno = e; perror(#apel); exit(EXIT_FAILURE); } } while (0)

struct proces {                     // un element din coada de așteptare
    pthread_cond_t trezit;
    int gata;
    struct proces *urm;
};

typedef struct {
    int value;                      // negativ: -value fire așteaptă
    struct proces *list;
    pthread_mutex_t garda;          // wait și signal sunt ele însele secțiuni critice, scurte
} semaphore;

void sem_wait_meu(semaphore *S)
{
    VERIF(pthread_mutex_lock(&S->garda));
    S->value--;
    if (S->value < 0) {
        struct proces eu = {.gata = 0, .urm = NULL}, **p = &S->list;
        VERIF(pthread_cond_init(&eu.trezit, NULL));
        while (*p)
            p = &(*p)->urm;
        *p = &eu;                   // la coadă: ordinea sosirii
        while (!eu.gata)            // block()
            VERIF(pthread_cond_wait(&eu.trezit, &S->garda));
        VERIF(pthread_cond_destroy(&eu.trezit));
    }
    VERIF(pthread_mutex_unlock(&S->garda));
}

void sem_signal_meu(semaphore *S)
{
    VERIF(pthread_mutex_lock(&S->garda));
    S->value++;
    if (S->value <= 0) {            // cineva aștepta
        struct proces *p = S->list;
        S->list = p->urm;
        p->gata = 1;                // wakeup(P)
        VERIF(pthread_cond_signal(&p->trezit));
    }
    VERIF(pthread_mutex_unlock(&S->garda));
}

semaphore S = {1, NULL, PTHREAD_MUTEX_INITIALIZER};
int contor, repetari;

int valoare(void)
{
    VERIF(pthread_mutex_lock(&S.garda));
    int v = S.value;
    VERIF(pthread_mutex_unlock(&S.garda));
    return v;
}

void *ordine(void *v)
{
    sem_wait_meu(&S);
    printf("intră firul %d\n", *(int *)v);
    sem_signal_meu(&S);
    return NULL;
}

void *numara(void *v)
{
    for (int i = 0; i < repetari; i++) {
        sem_wait_meu(&S);
        contor++;
        sem_signal_meu(&S);
    }
    return v;
}

int main(int argc, char **argv)
{
    int n = argc > 1 ? atoi(argv[1]) : 3;
    repetari = argc > 2 ? atoi(argv[2]) : 1000;
    if (n < 1 || n > 100 || repetari < 0) {
        fprintf(stderr, "utilizare: %s [fire] [repetări]\n", argv[0]);
        return EXIT_FAILURE;
    }
    pthread_t fire[n];
    int id[n];
    sem_wait_meu(&S);               // main ține semaforul: value = 0
    for (int i = 0; i < n; i++) {
        id[i] = i;
        VERIF(pthread_create(&fire[i], NULL, ordine, &id[i]));
        while (valoare() != -(i + 1))
            sched_yield();          // așteptăm să intre în coadă înaintea următorului
        printf("value = %d\n", valoare());
    }
    sem_signal_meu(&S);
    for (int i = 0; i < n; i++)
        VERIF(pthread_join(fire[i], NULL));
    printf("value = %d\n", valoare());

    for (int i = 0; i < n; i++)
        VERIF(pthread_create(&fire[i], NULL, numara, NULL));
    for (int i = 0; i < n; i++)
        VERIF(pthread_join(fire[i], NULL));
    printf("contor = %d\n", contor);
    VERIF(pthread_mutex_destroy(&S.garda));
    return 0;
}
// #endregion
