// #region solutie
#include <errno.h>
#include <pthread.h>
#include <sched.h>
#include <stdio.h>
#include <stdlib.h>

// Funcțiile pthread întorc codul erorii și nu setează errno.
#define VERIF(apel) do { int e = (apel); if (e) { errno = e; perror(#apel); exit(EXIT_FAILURE); } } while (0)

typedef struct {
    pthread_mutex_t mtx;
    pthread_cond_t cititori, scriitori;
    int citesc, scrie;                  // cine este înăuntru
    int cit_asteapta, scr_asteapta;     // cine este afară
} rwlock;

rwlock rw = {PTHREAD_MUTEX_INITIALIZER, PTHREAD_COND_INITIALIZER, PTHREAD_COND_INITIALIZER, 0, 0, 0, 0};

void start_citire(void)
{
    VERIF(pthread_mutex_lock(&rw.mtx));
    rw.cit_asteapta++;
    while (rw.scrie || rw.scr_asteapta > 0)    // cititorul nou cedează și scriitorilor care doar așteaptă
        VERIF(pthread_cond_wait(&rw.cititori, &rw.mtx));
    rw.cit_asteapta--;
    rw.citesc++;
    VERIF(pthread_mutex_unlock(&rw.mtx));
}

void stop_citire(void)
{
    VERIF(pthread_mutex_lock(&rw.mtx));
    if (--rw.citesc == 0)
        VERIF(pthread_cond_signal(&rw.scriitori));
    VERIF(pthread_mutex_unlock(&rw.mtx));
}

void start_scriere(void)
{
    VERIF(pthread_mutex_lock(&rw.mtx));
    rw.scr_asteapta++;
    while (rw.scrie || rw.citesc > 0)
        VERIF(pthread_cond_wait(&rw.scriitori, &rw.mtx));
    rw.scr_asteapta--;
    rw.scrie = 1;
    VERIF(pthread_mutex_unlock(&rw.mtx));
}

void stop_scriere(void)
{
    VERIF(pthread_mutex_lock(&rw.mtx));
    rw.scrie = 0;
    if (rw.scr_asteapta > 0)
        VERIF(pthread_cond_signal(&rw.scriitori));
    else
        VERIF(pthread_cond_broadcast(&rw.cititori));   // toți cititorii pot intra odată
    VERIF(pthread_mutex_unlock(&rw.mtx));
}

int a = 0, b = 0, repetari;             // scriitorii păstrează a == b
int nepotriviri = 0;
pthread_mutex_t m_nep = PTHREAD_MUTEX_INITIALIZER;

void *un_scriitor(void *v) { start_scriere(); printf("scriitorul a intrat\n"); stop_scriere(); return v; }
void *un_cititor(void *v) { start_citire(); printf("cititorul a intrat\n"); stop_citire(); return v; }

void *scrie_mult(void *v)
{
    for (int i = 0; i < repetari; i++) {
        start_scriere();
        a++;
        b++;
        stop_scriere();
    }
    return v;
}

void *citeste_mult(void *v)
{
    for (int i = 0; i < repetari; i++) {
        start_citire();
        int bine = (a == b);
        stop_citire();
        if (!bine) {
            VERIF(pthread_mutex_lock(&m_nep));
            nepotriviri++;
            VERIF(pthread_mutex_unlock(&m_nep));
        }
    }
    return v;
}

void asteapta_pana(int *numar)          // până când exact un fir așteaptă
{
    for (int gata = 0; !gata; sched_yield()) {
        VERIF(pthread_mutex_lock(&rw.mtx));
        gata = (*numar == 1);
        VERIF(pthread_mutex_unlock(&rw.mtx));
    }
}

int main(int argc, char **argv)
{
    int m = argc > 1 ? atoi(argv[1]) : 4, k = argc > 2 ? atoi(argv[2]) : 2;
    repetari = argc > 3 ? atoi(argv[3]) : 1000;
    if (m < 1 || k < 1 || m > 100 || k > 100 || repetari < 1) {
        fprintf(stderr, "utilizare: %s [cititori] [scriitori] [repetări]\n", argv[0]);
        return EXIT_FAILURE;
    }
    // 1. main citește; vine un scriitor, apoi un cititor nou
    pthread_t s, c, fire[m + k];
    start_citire();
    VERIF(pthread_create(&s, NULL, un_scriitor, NULL));
    asteapta_pana(&rw.scr_asteapta);
    VERIF(pthread_create(&c, NULL, un_cititor, NULL));
    asteapta_pana(&rw.cit_asteapta);
    stop_citire();
    VERIF(pthread_join(s, NULL));
    VERIF(pthread_join(c, NULL));

    // 2. multe fire deodată
    for (int i = 0; i < m + k; i++)
        VERIF(pthread_create(&fire[i], NULL, i < m ? citeste_mult : scrie_mult, NULL));
    for (int i = 0; i < m + k; i++)
        VERIF(pthread_join(fire[i], NULL));
    printf("a = %d, b = %d, nepotriviri = %d\n", a, b, nepotriviri);
    VERIF(pthread_mutex_destroy(&m_nep));
    VERIF(pthread_cond_destroy(&rw.scriitori));
    VERIF(pthread_cond_destroy(&rw.cititori));
    VERIF(pthread_mutex_destroy(&rw.mtx));
    return 0;
}
// #endregion
