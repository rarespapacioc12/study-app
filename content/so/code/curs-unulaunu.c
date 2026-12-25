// #region solutie
#define _GNU_SOURCE
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

#define MAX 100
struct id { pid_t pid, tid; };

static void *cine_sunt(void *arg) {
    struct id *x = arg;
    x->pid = getpid();
    x->tid = gettid();          // id-ul din kernel al thread-ului
    return NULL;
}

int main(int argc, char *argv[]) {
    int k = argc == 2 ? atoi(argv[1]) : 0;
    if (k < 1 || k > MAX) { fprintf(stderr, "utilizare: %s <1..%d>\n", argv[0], MAX); return 1; }
    pthread_t t[MAX];
    struct id x[MAX];
    for (int i = 0; i < k; i++) {
        int e = pthread_create(&t[i], NULL, cine_sunt, &x[i]);
        if (e) { fprintf(stderr, "pthread_create: %s\n", strerror(e)); return 1; }
    }
    printf("main: pid %d tid %d\n", getpid(), gettid());
    for (int i = 0; i < k; i++) {
        int e = pthread_join(t[i], NULL);
        if (e) { fprintf(stderr, "pthread_join: %s\n", strerror(e)); return 1; }
        printf("thread %d: pid %d tid %d\n", i, x[i].pid, x[i].tid);
    }
    return 0;
}
// #endregion
