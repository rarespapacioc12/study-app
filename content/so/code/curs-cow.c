// #region solutie
#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/resource.h>
#include <sys/wait.h>
#include <unistd.h>

static int numar(const char *s, int min) {      // întreg valid, cel puțin min
    char *e;
    errno = 0;
    long v = strtol(s, &e, 10);
    if (*s == 0 || *e != 0 || errno != 0 || v < min || v > INT_MAX) {
        fprintf(stderr, "argument invalid: %s\n", s);
        exit(1);
    }
    return (int)v;
}

enum { PAGINI = 64, DIM = 4096 };
static _Alignas(DIM) char zona[PAGINI * DIM];

static long pagefaults(void) {
    struct rusage r;
    if (getrusage(RUSAGE_SELF, &r) < 0) { perror("getrusage"); exit(1); }
    return r.ru_minflt;
}

int main(int argc, char **argv) {
    if (argc != 2) { fprintf(stderr, "utilizare: %s <pagini modificate de copil>\n", argv[0]); return 1; }
    int k = numar(argv[1], 0);
    if (k > PAGINI) { fprintf(stderr, "cel mult %d pagini\n", PAGINI); return 1; }
    memset(zona, 'P', sizeof zona);             // toate paginile părintelui sunt acum în memorie

    pid_t pid = fork();
    if (pid < 0) { perror("fork"); return 1; }
    if (pid == 0) {
        volatile char *z = zona;
        int citite = 0;
        pagefaults();
        long a = pagefaults();
        for (int i = 0; i < PAGINI; i++) citite += z[i * DIM] == 'P';   // doar citire: paginile rămân comune
        long b = pagefaults();
        for (int i = 0; i < k; i++) z[i * DIM] = 'C';                   // scriere: nucleul copiază pagina
        long c = pagefaults();
        printf("copil: citește %d pagini, %ld page fault-uri\n", citite, b - a);
        printf("copil: modifică %d pagini, %ld page fault-uri\n", k, c - b);
        printf("copil: adresa %p, valoarea %c\n", (void *)zona, zona[0]);
        return 0;                               // return din main golește și bufferul lui printf
    }
    int st;
    if (waitpid(pid, &st, 0) < 0) { perror("waitpid"); return 1; }
    if (!WIFEXITED(st) || WEXITSTATUS(st) != 0) { fprintf(stderr, "copilul a eșuat\n"); return 1; }
    printf("părinte: adresa %p, valoarea %c\n", (void *)zona, zona[0]);
    return 0;
}
// #endregion
