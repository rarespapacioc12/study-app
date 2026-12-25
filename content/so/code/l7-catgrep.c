// #region solutie
#include <stdio.h>
#include <sys/wait.h>
#include <unistd.h>

int main(int argc, char *argv[]) {
    if (argc != 3) { fprintf(stderr, "utilizare: %s fisier sir\n", argv[0]); return 1; }
    int fd[2];
    if (pipe(fd) < 0) { perror("pipe"); return 1; }

    pid_t cat = fork();
    if (cat < 0) { perror("fork"); return 1; }
    if (cat == 0) {                               // cat fisier, cu stdout în pipe
        if (dup2(fd[1], STDOUT_FILENO) < 0) { perror("dup2"); _exit(1); }
        close(fd[0]); close(fd[1]);
        execlp("cat", "cat", argv[1], NULL);
        perror("cat"); _exit(127);
    }
    pid_t grep = fork();
    if (grep < 0) { perror("fork"); close(fd[0]); close(fd[1]); wait(NULL); return 1; }
    if (grep == 0) {                              // grep sir, cu stdin din pipe
        if (dup2(fd[0], STDIN_FILENO) < 0) { perror("dup2"); _exit(1); }
        close(fd[0]); close(fd[1]);
        execlp("grep", "grep", argv[2], NULL);
        perror("grep"); _exit(127);
    }
    close(fd[0]); close(fd[1]);                   // altfel grep nu vede sfârșitul datelor
    int status = 0;
    if (waitpid(cat, NULL, 0) < 0 || waitpid(grep, &status, 0) < 0) { perror("waitpid"); return 1; }
    return WIFEXITED(status) ? WEXITSTATUS(status) : 1;   // ca în shell: codul ultimei comenzi
}
// #endregion
