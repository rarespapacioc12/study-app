// #region solutie
#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <unistd.h>

int main(int argc, char *argv[]) {
    int fd[2];
    if (pipe(fd) < 0) { perror("pipe"); return 1; }
    pid_t pid = fork();
    if (pid < 0) { perror("fork"); return 1; }

    if (pid == 0) {                               // copilul: citește până la sfârșit și adună
        close(fd[1]);
        long x, suma = 0;
        ssize_t r;
        while ((r = read(fd[0], &x, sizeof x)) == (ssize_t)sizeof x) suma += x;
        close(fd[0]);
        if (r != 0) { fprintf(stderr, "date incomplete\n"); return 1; }
        printf("Suma: %ld\n", suma);
        return 0;
    }

    close(fd[0]);                                 // părintele: trimite numerele
    int rau = 0;
    for (int i = 1; i < argc && !rau; i++) {
        char *rest;
        long x = strtol(argv[i], &rest, 10);
        if (rest == argv[i] || *rest) { fprintf(stderr, "numar gresit: %s\n", argv[i]); rau = 1; }
        else if (write(fd[1], &x, sizeof x) != (ssize_t)sizeof x) { perror("write"); rau = 1; }
    }
    close(fd[1]);                                 // copilul vede sfârșitul listei
    int status;
    if (wait(&status) < 0) { perror("wait"); return 1; }
    return rau || status != 0;
}
// #endregion
