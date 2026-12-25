// #region solutie
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct sarcina { const int *v; int begin, end; long long suma; };
static int prag;
static atomic_int sarcini, frunze;

static void verifica(int e, const char *ce) {
    if (e) { fprintf(stderr, "%s: %s\n", ce, strerror(e)); exit(1); }
}

static void *compute(void *arg) {
    struct sarcina *s = arg;
    s->suma = 0;
    sarcini++;
    if (s->end - s->begin < prag) {                 // destul de mică: o rezolvăm direct
        frunze++;
        for (int i = s->begin; i <= s->end; i++) s->suma += s->v[i];
        return NULL;
    }
    int mid = (s->begin + s->end) / 2;
    struct sarcina st = { s->v, s->begin, mid, 0 }, dr = { s->v, mid + 1, s->end, 0 };
    pthread_t a, b;
    verifica(pthread_create(&a, NULL, compute, &st), "pthread_create");    // fork
    verifica(pthread_create(&b, NULL, compute, &dr), "pthread_create");
    verifica(pthread_join(a, NULL), "pthread_join");                       // join
    verifica(pthread_join(b, NULL), "pthread_join");
    s->suma = st.suma + dr.suma;
    return NULL;
}

int main(int argc, char *argv[]) {
    int n = argc == 3 ? atoi(argv[1]) : 0;
    prag = argc == 3 ? atoi(argv[2]) : 0;
    if (n < 1 || prag < 1 || n / prag > 100) { fprintf(stderr, "utilizare: %s <size> <threshold>, size/threshold <= 100\n", argv[0]); return 1; }
    int *v = malloc(n * sizeof *v);
    if (v == NULL) { perror("malloc"); return 1; }
    for (int i = 0; i < n; i++) v[i] = i + 1;
    struct sarcina s = { v, 0, n - 1, 0 };
    compute(&s);
    printf("suma %lld, sarcini %d, frunze %d\n", s.suma, sarcini, frunze);
    free(v);
    return 0;
}
// #endregion
