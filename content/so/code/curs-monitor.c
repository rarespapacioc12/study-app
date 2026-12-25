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

// ---- monitorul (C6:48) ----
sem_t mutex, next;                 // 1, 0
int next_count = 0;                // fire suspendate după un signal
int activ = 0, activ_max = 0;      // doar pentru verificare

void sunt_activ(void) { if (++activ > activ_max) activ_max = activ; }

void elibereaza(void)              // întâi cei care au dat signal, apoi cei de la intrare
{
    activ--;
    if (next_count > 0)
        VERIF_SEM(sem_post(&next));
    else
        VERIF_SEM(sem_post(&mutex));
}
void intra(void) { VERIF_SEM(sem_wait(&mutex)); sunt_activ(); }
void iese(void) { elibereaza(); }

// ---- variabila condiție (C6:49, C6:50) ----
typedef struct { sem_t sem; int count; } conditie;

void c_wait(conditie *x)
{
    x->count++;
    elibereaza();
    VERIF_SEM(sem_wait(&x->sem));
    sunt_activ();
    x->count--;
}

void c_signal(conditie *x)
{
    if (x->count > 0) {
        next_count++;
        activ--;
        VERIF_SEM(sem_post(&x->sem));   // cel trezit continuă imediat
        VERIF_SEM(sem_wait(&next));     // cel care a semnalat așteaptă
        sunt_activ();
        next_count--;
    }
}

// ---- folosire: un buffer cu un singur loc ----
conditie gol, plin;
int ocupat = 0, valoare, greseli = 0, repetari;
long suma = 0;

void pune(int v)
{
    intra();
    if (ocupat)                    // ajunge if: signal predă direct monitorul
        c_wait(&gol);
    greseli += ocupat;
    valoare = v;
    ocupat = 1;
    c_signal(&plin);
    iese();
}

void ia(void)
{
    intra();
    if (!ocupat)
        c_wait(&plin);
    greseli += !ocupat;
    suma += valoare;
    ocupat = 0;
    c_signal(&gol);
    iese();
}

void *producator(void *v) { for (int i = 1; i <= repetari; i++) pune(i); return v; }
void *consumator(void *v) { for (int i = 1; i <= repetari; i++) ia(); return v; }

int main(int argc, char **argv)
{
    int n = argc > 1 ? atoi(argv[1]) : 3;
    repetari = argc > 2 ? atoi(argv[2]) : 1000;
    if (n < 1 || n > 100 || repetari < 1) {
        fprintf(stderr, "utilizare: %s [perechi de fire] [repetări]\n", argv[0]);
        return EXIT_FAILURE;
    }
    VERIF_SEM(sem_init(&mutex, 0, 1));
    VERIF_SEM(sem_init(&next, 0, 0));
    VERIF_SEM(sem_init(&gol.sem, 0, 0));
    VERIF_SEM(sem_init(&plin.sem, 0, 0));
    pthread_t p[n], c[n];
    for (int i = 0; i < n; i++) {
        VERIF(pthread_create(&p[i], NULL, producator, NULL));
        VERIF(pthread_create(&c[i], NULL, consumator, NULL));
    }
    for (int i = 0; i < n; i++) {
        VERIF(pthread_join(p[i], NULL));
        VERIF(pthread_join(c[i], NULL));
    }
    printf("suma = %ld, greșeli = %d, activ maxim = %d\n", suma, greseli, activ_max);
    VERIF_SEM(sem_destroy(&plin.sem));
    VERIF_SEM(sem_destroy(&gol.sem));
    VERIF_SEM(sem_destroy(&next));
    VERIF_SEM(sem_destroy(&mutex));
    return 0;
}
// #endregion
