// #region solutie
#include <errno.h>
#include <pthread.h>
#include <sched.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define NUM_THREADS 5

static void verifica(int cod, const char *ce)
{
    if (cod != 0) {
        fprintf(stderr, "%s: %s\n", ce, strerror(cod));
        exit(1);
    }
}

static const char *nume(int politica)
{
    return politica == SCHED_OTHER ? "SCHED_OTHER" : politica == SCHED_RR ? "SCHED_RR"
         : politica == SCHED_FIFO ? "SCHED_FIFO" : "alta";
}

/* Fiecare fir raporteaza politica cu care ruleaza de fapt. */
static void *runner(void *param)
{
    struct sched_param sp;
    verifica(pthread_getschedparam(pthread_self(), param, &sp), "pthread_getschedparam");
    return NULL;
}

/* Porneste firele cu atributele date; intoarce codul primului pthread_create esuat. */
static int porneste(pthread_attr_t *attr, const char *caz)
{
    pthread_t tid[NUM_THREADS];
    int politica[NUM_THREADS], create = 0, cod = 0;
    while (create < NUM_THREADS
           && (cod = pthread_create(&tid[create], attr, runner, &politica[create])) == 0)
        create++;
    for (int i = 0; i < create; i++)
        verifica(pthread_join(tid[i], NULL), "pthread_join");
    if (cod == 0)
        printf("%s: firele au rulat cu %s\n", caz, nume(politica[0]));
    else
        printf("%s: %s\n", caz, strerror(cod));
    return cod;
}

int main(void)
{
    pthread_attr_t attr;
    struct sched_param sp = {0};
    int politica;

    verifica(pthread_attr_init(&attr), "pthread_attr_init");
    verifica(pthread_attr_getschedpolicy(&attr, &politica), "pthread_attr_getschedpolicy");
    printf("implicit: %s\n", nume(politica));

    /* ca in curs: doar politica; atributul de mostenire o face ignorata */
    verifica(pthread_attr_setschedpolicy(&attr, SCHED_FIFO), "pthread_attr_setschedpolicy");
    verifica(porneste(&attr, "mostenit"), "pthread_create");

    /* corect: prioritate valida pentru SCHED_FIFO si PTHREAD_EXPLICIT_SCHED */
    sp.sched_priority = sched_get_priority_min(SCHED_FIFO);
    verifica(pthread_attr_setschedparam(&attr, &sp), "pthread_attr_setschedparam");
    verifica(pthread_attr_setinheritsched(&attr, PTHREAD_EXPLICIT_SCHED), "pthread_attr_setinheritsched");
    int cod = porneste(&attr, "explicit");
    if (cod != 0 && cod != EPERM) /* EPERM: fara drepturi de timp real, rezultat asteptat */
        verifica(cod, "pthread_create");
    verifica(pthread_attr_destroy(&attr), "pthread_attr_destroy");
    return 0;
}
// #endregion
