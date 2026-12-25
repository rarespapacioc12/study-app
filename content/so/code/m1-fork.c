// #region solutie
#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <unistd.h>

int main(int argc, char *argv[]) {
    int n = argc == 2 ? atoi(argv[1]) : 5;
    if (n > 12) { fprintf(stderr, "n cel mult 12\n"); return 1; }
    int p[2];
    if (pipe(p) < 0) { perror("pipe"); return 1; }
    pid_t radacina = getpid();

    while (n > 0) {
        pid_t pid = fork();
        if (pid < 0) { perror("fork"); _exit(1); }
        n -= (pid == 0 ? 2 : 1);                  // bucla din enunț
    }

    char semn = n == 0 ? '0' : '-';               // cu ce valoare a ieșit din buclă: 0 sau -1
    if (write(p[1], &semn, 1) != 1) _exit(1);
    close(p[1]);
    if (getpid() != radacina) {
        while (wait(NULL) > 0) ;
        _exit(0);
    }
    int zero = 0, minus = 0;
    char c;
    while (read(p[0], &c, 1) > 0) c == '0' ? zero++ : minus++;
    while (wait(NULL) > 0) ;
    printf("%d procese, %d cu n = 0, %d cu n = -1\n", zero + minus, zero, minus);
    return 0;
}
// #endregion
