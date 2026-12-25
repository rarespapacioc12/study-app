// #region solutie
#include <stdio.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void) {
    int fd[2];
    if (pipe(fd) < 0) { perror("pipe"); return 1; }
    pid_t pid = fork();
    if (pid < 0) { perror("fork"); return 1; }
    if (pid == 0) {
        close(fd[1]);
        if (dup2(fd[0], STDIN_FILENO) < 0) { perror("dup2"); return 1; }
        close(fd[0]);                             // a rămas copia, descriptorul 0
        char buf[100];
        if (scanf("%99s", buf) != 1) { fprintf(stderr, "nimic de citit\n"); return 1; }
        printf("Copilul a primit: %s\n", buf);
        return 0;
    }
    close(fd[0]);
    if (dup2(fd[1], STDOUT_FILENO) < 0) { perror("dup2"); return 1; }
    close(fd[1]);
    printf("Salut");                              // merge în pipe, nu pe ecran
    if (fclose(stdout) != 0) { perror("fclose"); return 1; }   // golește bufferul și închide capătul
    int status;
    if (wait(&status) < 0) { perror("wait"); return 1; }
    return status != 0;
}
// #endregion
