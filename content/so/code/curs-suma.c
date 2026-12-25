// #region solutie
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long long sum = 0;                   // partajată de thread-uri

static void *runner(void *param) {
    int upper = atoi(param);
    for (int i = 1; i <= upper; i++) sum += i;
    pthread_exit(0);
}

int main(int argc, char *argv[]) {
    if (argc != 2 || atoi(argv[1]) < 0) { fprintf(stderr, "utilizare: %s <n >= 0>\n", argv[0]); return 1; }

    pthread_t tid;
    pthread_attr_t attr;
    int e = pthread_attr_init(&attr);
    if (!e) e = pthread_create(&tid, &attr, runner, argv[1]);
    if (e) { fprintf(stderr, "creare: %s\n", strerror(e)); return 1; }
    pthread_attr_destroy(&attr);
    e = pthread_join(tid, NULL);            // abia după join citim sum
    if (e) { fprintf(stderr, "pthread_join: %s\n", strerror(e)); return 1; }
    printf("sum = %lld\n", sum);
    return 0;
}
// #endregion
