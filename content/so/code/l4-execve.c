// #region solutie
#include <errno.h>
#include <stdio.h>
#include <string.h>
#include <sys/wait.h>
#include <unistd.h>

int main(int argc, char *argv[]) {
    if (argc != 2) { fprintf(stderr, "utilizare: %s cale_program\n", argv[0]); return 1; }
    pid_t pid = fork();
    if (pid < 0) { perror("fork"); return 1; }
    if (pid == 0) {
        char *args[] = {argv[1], NULL};
        char *envp[] = {NULL};
        execve(argv[1], args, envp);
        fprintf(stderr, "execve %s: %s\n", argv[1], strerror(errno));   // doar la eroare
        _exit(127);
    }
    int status;
    if (waitpid(pid, &status, 0) < 0) { perror("waitpid"); return 1; }
    return WIFEXITED(status) ? WEXITSTATUS(status) : 1;
}
// #endregion
