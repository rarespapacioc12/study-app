// #region solutie
#include <errno.h>
#include <pthread.h>
#include <sched.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

// Funcțiile pthread întorc codul erorii și nu setează errno.
#define VERIF(apel) do { int e = (apel); if (e) { errno = e; perror(#apel); exit(EXIT_FAILURE); } } while (0)

int disponibile, asteapta, cu_while;
pthread_mutex_t mtx = PTHREAD_MUTEX_INITIALIZER;
pthread_cond_t cond = PTHREAD_COND_INITIALIZER;

void *consumator(void *v)
{
    VERIF(pthread_mutex_lock(&mtx));
    asteapta++;
    if (cu_while) {
        while (disponibile == 0)                    // retestează după fiecare trezire
            VERIF(pthread_cond_wait(&cond, &mtx));
    } else {
        if (disponibile == 0)                       // greșit: crede că trezirea înseamnă condiție adevărată
            VERIF(pthread_cond_wait(&cond, &mtx));
    }
    disponibile--;
    VERIF(pthread_mutex_unlock(&mtx));
    return v;
}

void adauga_una(void)
{
    VERIF(pthread_mutex_lock(&mtx));
    disponibile++;
    VERIF(pthread_cond_broadcast(&cond));
    VERIF(pthread_mutex_unlock(&mtx));
}

int main(int argc, char **argv)
{
    if (argc != 2 || (strcmp(argv[1], "if") && strcmp(argv[1], "while"))) {
        fprintf(stderr, "utilizare: %s if|while\n", argv[0]);
        return EXIT_FAILURE;
    }
    cu_while = !strcmp(argv[1], "while");
    pthread_t a, b;
    VERIF(pthread_create(&a, NULL, consumator, NULL));
    VERIF(pthread_create(&b, NULL, consumator, NULL));
    for (int gata = 0; !gata; sched_yield()) {      // până când ambele fire așteaptă pe cond
        VERIF(pthread_mutex_lock(&mtx));
        gata = (asteapta == 2);
        VERIF(pthread_mutex_unlock(&mtx));
    }
    adauga_una();                                   // o singură resursă, două fire trezite
    if (cu_while)
        adauga_una();                               // al doilea a rămas în așteptare și are nevoie de resursa lui
    VERIF(pthread_join(a, NULL));
    VERIF(pthread_join(b, NULL));
    printf("%s: disponibile = %d\n", argv[1], disponibile);
    VERIF(pthread_cond_destroy(&cond));
    VERIF(pthread_mutex_destroy(&mtx));
    return 0;
}
// #endregion
