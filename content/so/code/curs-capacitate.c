// #region solutie
#define _GNU_SOURCE
#include <errno.h>
#include <fcntl.h>
#include <stdio.h>
#include <unistd.h>

int main(void) {
    int fd[2];
    if (pipe2(fd, O_NONBLOCK) < 0) { perror("pipe2"); return 1; }
    char c = 'x';
    if (read(fd[0], &c, 1) < 0 && errno == EAGAIN) printf("receive neblocant pe link gol: niciun mesaj\n");
    long n = 0;
    while (write(fd[1], &c, 1) == 1) n++;         // scrie până când nu mai încape
    if (errno != EAGAIN) { perror("write"); return 1; }
    printf("send neblocant: link plin dupa %ld octeti\n", n);
    close(fd[0]);
    close(fd[1]);
    return 0;
}
// #endregion
