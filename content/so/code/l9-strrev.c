// #region solutie
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static void *inverseaza(void *arg) {
    const char *s = arg;
    size_t n = strlen(s);
    char *r = malloc(n + 1);        // pe heap: stiva thread-ului dispare la terminare
    if (r == NULL) return NULL;
    for (size_t i = 0; i < n; i++) r[i] = s[n - 1 - i];
    r[n] = '\0';
    return r;                       // ajunge la pthread_join
}

int main(int argc, char *argv[]) {
    if (argc != 2) { fprintf(stderr, "utilizare: %s <sir>\n", argv[0]); return 1; }

    pthread_t thr;
    void *rezultat;
    int e = pthread_create(&thr, NULL, inverseaza, argv[1]);
    if (e) { fprintf(stderr, "pthread_create: %s\n", strerror(e)); return 1; }
    e = pthread_join(thr, &rezultat);
    if (e) { fprintf(stderr, "pthread_join: %s\n", strerror(e)); return 1; }

    if (rezultat == NULL) { fprintf(stderr, "memorie insuficienta\n"); return 1; }
    printf("%s\n", (char *)rezultat);
    free(rezultat);
    return 0;
}
// #endregion
