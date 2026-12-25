// #region solutie
#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <unistd.h>

unsigned long long citeste(const char *s) {       // 0 = argument greșit
    char *rest;
    if (*s < '0' || *s > '9') return 0;
    errno = 0;
    unsigned long long n = strtoull(s, &rest, 10);
    return errno || *rest ? 0 : n;
}

int collatz(unsigned long long n) {
    printf("%llu: %llu", n, n);
    while (n != 1) {
        if (n % 2 == 0) n /= 2;
        else if (n > (ULLONG_MAX - 1) / 3) { printf(" depasire\n"); return 1; }
        else n = 3 * n + 1;
        printf(" %llu", n);
    }
    printf(".\n");
    return 0;
}

int main(int argc, char *argv[]) {
    if (argc < 2) { fprintf(stderr, "utilizare: %s n1 [n2 ...]\n", argv[0]); return 1; }
    for (int i = 1; i < argc; i++)
        if (citeste(argv[i]) == 0) { fprintf(stderr, "numar gresit: %s\n", argv[i]); return 1; }

    printf("Starting parent %d\n", getpid());
    fflush(stdout);                               // altfel fiecare copil moștenește linia în buffer
    int rau = 0;
    for (int i = 1; i < argc; i++) {
        pid_t pid = fork();
        if (pid < 0) { perror("fork"); rau = 1; break; }
        if (pid == 0) {
            int r = collatz(citeste(argv[i]));
            printf("Done Parent %d Me %d\n", getppid(), getpid());
            return r;                             // copilul nu mai continuă bucla
        }
    }
    int status;
    while (wait(&status) > 0)                     // câte un wait pentru fiecare copil
        if (!WIFEXITED(status) || WEXITSTATUS(status) != 0) rau = 1;
    printf("Done Parent %d Me %d\n", getppid(), getpid());
    return rau;
}
// #endregion
