// #region solutie
#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <unistd.h>

// Întoarce 0 dacă textul nu este un număr natural nenul.
unsigned long long citeste(const char *s) {
    char *rest;
    if (*s < '0' || *s > '9') return 0;           // refuză și semnul minus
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
    unsigned long long n = argc == 2 ? citeste(argv[1]) : 0;
    if (n == 0) { fprintf(stderr, "utilizare: %s numar_natural_nenul\n", argv[0]); return 1; }

    pid_t pid = fork();
    if (pid < 0) { perror("fork"); return 1; }
    if (pid == 0) return collatz(n);              // return din main golește și bufferul

    int status;
    if (waitpid(pid, &status, 0) < 0) { perror("waitpid"); return 1; }
    printf("Child %d finished\n", pid);
    return WIFEXITED(status) ? WEXITSTATUS(status) : 1;
}
// #endregion
