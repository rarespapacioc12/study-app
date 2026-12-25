// #region solutie
#include <stdio.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void) {
    pid_t pid = fork();
    if (pid < 0) { perror("fork"); return 1; }
    if (pid == 0) {                               // copilul devine ls
        char *argv[] = {"/bin/ls", NULL};
        char *envp[] = {NULL};
        execve(argv[0], argv, envp);
        perror("execve");                         // ajungem aici doar la eroare
        _exit(127);
    }
    printf("My PID=%d, Child PID=%d\n", getpid(), pid);
    fflush(stdout);                               // afișăm înainte să așteptăm
    int status;
    if (waitpid(pid, &status, 0) < 0) { perror("waitpid"); return 1; }
    printf("Child %d finished\n", pid);
    return WIFEXITED(status) && WEXITSTATUS(status) == 0 ? 0 : 1;
}
// #endregion
