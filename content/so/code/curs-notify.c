// #region solutie
#include <errno.h>
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>

// Funcțiile pthread întorc codul erorii și nu setează errno.
#define VERIF(apel) do { int e = (apel); if (e) { errno = e; perror(#apel); exit(EXIT_FAILURE); } } while (0)

// BoundedBuffer din Java, tradus în C: un lock și o singură mulțime de așteptare.
#define BUFFER_SIZE 1
int buffer[BUFFER_SIZE], count = 0, in = 0, out = 0;
pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
pthread_cond_t wait_set = PTHREAD_COND_INITIALIZER;
int repetari;
long suma = 0;

void insert(int item)
{
    VERIF(pthread_mutex_lock(&lock));
    while (count == BUFFER_SIZE)
        VERIF(pthread_cond_wait(&wait_set, &lock));
    buffer[in] = item;
    in = (in + 1) % BUFFER_SIZE;
    count++;
    VERIF(pthread_cond_broadcast(&wait_set));      // notifyAll(), nu notify()
    VERIF(pthread_mutex_unlock(&lock));
}

int remove_item(void)
{
    VERIF(pthread_mutex_lock(&lock));
    while (count == 0)
        VERIF(pthread_cond_wait(&wait_set, &lock));
    int item = buffer[out];
    out = (out + 1) % BUFFER_SIZE;
    count--;
    suma += item;
    VERIF(pthread_cond_broadcast(&wait_set));
    VERIF(pthread_mutex_unlock(&lock));
    return item;
}

void *producator(void *v) { for (int i = 1; i <= repetari; i++) insert(i); return v; }
void *consumator(void *v) { for (int i = 1; i <= repetari; i++) remove_item(); return v; }

int main(int argc, char **argv)
{
    int n = argc > 1 ? atoi(argv[1]) : 2;
    repetari = argc > 2 ? atoi(argv[2]) : 1000;
    if (n < 1 || n > 100 || repetari < 1) {
        fprintf(stderr, "utilizare: %s [perechi] [repetări]\n", argv[0]);
        return EXIT_FAILURE;
    }
    pthread_t p[n], c[n];
    for (int i = 0; i < n; i++) {
        VERIF(pthread_create(&p[i], NULL, producator, NULL));
        VERIF(pthread_create(&c[i], NULL, consumator, NULL));
    }
    for (int i = 0; i < n; i++) {
        VERIF(pthread_join(p[i], NULL));
        VERIF(pthread_join(c[i], NULL));
    }
    printf("suma = %ld, rămase în buffer = %d\n", suma, count);
    VERIF(pthread_cond_destroy(&wait_set));
    VERIF(pthread_mutex_destroy(&lock));
    return 0;
}
// #endregion
