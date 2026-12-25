// #region solutie
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/mman.h>
#include <sys/wait.h>
#include <unistd.h>

struct rezultat { long prime, oprit_la; };        // oprit_la = 0: și-a terminat intervalul

volatile sig_atomic_t stop = 0;
void la_sigint(int semnal) { (void)semnal; stop = 1; }

int prim(long x) {
    if (x < 2) return 0;
    for (long d = 2; d * d <= x; d++)
        if (x % d == 0) return 0;
    return 1;
}

int main(int argc, char *argv[]) {
    long n = argc == 3 ? atol(argv[1]) : 0, k = argc == 3 ? atol(argv[2]) : 0;
    if (n < 1 || k < 1 || k > n) { fprintf(stderr, "utilizare: %s N K, cu 1 <= K <= N\n", argv[0]); return 1; }

    struct rezultat *r = mmap(NULL, k * sizeof *r, PROT_READ | PROT_WRITE, MAP_SHARED | MAP_ANONYMOUS, -1, 0);
    if (r == MAP_FAILED) { perror("mmap"); return 1; }

    struct sigaction sa = {0};
    sa.sa_handler = la_sigint;                    // instalat înainte de fork: copiii îl moștenesc
    sigemptyset(&sa.sa_mask);
    sa.sa_flags = SA_RESTART;                     // waitpid din părinte se reia
    if (sigaction(SIGINT, &sa, NULL) < 0) { perror("sigaction"); return 1; }

    long q = n / k, rest = n % k;                 // primele `rest` intervale au un număr în plus
    pid_t *pid = malloc(k * sizeof *pid);
    if (pid == NULL) { perror("malloc"); return 1; }
    for (long i = 0; i < k; i++) {
        pid[i] = fork();
        if (pid[i] < 0) {
            perror("fork");
            while (i-- > 0) kill(pid[i], SIGKILL);
            while (wait(NULL) > 0) ;
            return 1;
        }
        if (pid[i] == 0) {
            long a = i * q + (i < rest ? i : rest) + 1, b = a + q - 1 + (i < rest), x, prime = 0;
            printf("COPIL: %d, PARINTE: %d\n", getpid(), getppid());
            fflush(stdout);
            for (x = a; x <= b && !stop; x++) prime += prim(x);
            r[i].prime = prime;                   // prime din [a, x - 1]
            r[i].oprit_la = x <= b ? x : 0;       // x = primul număr neverificat
            _exit(0);
        }
    }

    int rau = 0;
    long total = 0;
    for (long i = 0; i < k; i++) {
        int status;
        if (waitpid(pid[i], &status, 0) < 0) { perror("waitpid"); rau = 1; }
        else if (!WIFEXITED(status)) { fprintf(stderr, "copil %ld: oprit de semnalul %d\n", i, WTERMSIG(status)); rau = 1; }
    }
    for (long i = 0; i < k; i++) {
        long a = i * q + (i < rest ? i : rest) + 1, b = a + q - 1 + (i < rest);
        printf("copil %ld: [%ld, %ld] a gasit %ld numere prime\n", i, a, b, r[i].prime);
        if (r[i].oprit_la) printf("si a fost oprit la %ld\n", r[i].oprit_la);
        total += r[i].prime;
    }
    printf("in total %ld de numere prime\n", total);
    free(pid);
    munmap(r, k * sizeof *r);
    return rau;
}
// #endregion
