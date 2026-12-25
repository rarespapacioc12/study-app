// #region solutie
#include <sched.h>
#include <stdatomic.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/mman.h>
#include <sys/wait.h>
#include <unistd.h>

#define BUFFER_SIZE 10

struct comun {
    int buffer[BUFFER_SIZE];
    atomic_int in, out;                           // int simplu ar permite compilatorului să strice așteptarea
};

int main(int argc, char *argv[]) {
    int n = argc == 2 ? atoi(argv[1]) : 1000;
    struct comun *c = mmap(NULL, sizeof *c, PROT_READ | PROT_WRITE, MAP_SHARED | MAP_ANONYMOUS, -1, 0);
    if (c == MAP_FAILED) { perror("mmap"); return 1; }
    pid_t pid = fork();                           // memoria începe cu zero: in = out = 0
    if (pid < 0) { perror("fork"); return 1; }

    if (pid == 0) {                               // producătorul: doar el scrie `in`
        for (int i = 1; i <= n; i++) {
            while ((c->in + 1) % BUFFER_SIZE == c->out) sched_yield();   // plin
            c->buffer[c->in] = i;
            c->in = (c->in + 1) % BUFFER_SIZE;    // abia acum elementul devine vizibil
        }
        _exit(0);
    }
    int ordine = 1;                               // consumatorul: doar el scrie `out`
    for (int i = 1; i <= n; i++) {
        while (c->in == c->out) sched_yield();    // gol
        if (c->buffer[c->out] != i) ordine = 0;
        c->out = (c->out + 1) % BUFFER_SIZE;
    }
    if (wait(NULL) < 0) { perror("wait"); return 1; }
    printf("%d elemente, %s\n", n, ordine ? "toate in ordine" : "GRESIT");
    munmap(c, sizeof *c);
    return !ordine;
}
// #endregion
