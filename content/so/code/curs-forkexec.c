// #region solutie
#include <stdio.h>
#include <sys/types.h>
#include <sys/wait.h>                             // lipsește pe slide, dar declară wait
#include <unistd.h>

int main(void) {
    pid_t pid = fork();
    if (pid < 0) { fprintf(stderr, "Fork Failed\n"); return 1; }
    else if (pid == 0) {
        execlp("/bin/ls", "ls", NULL);
        perror("execlp");
        _exit(127);
    }
    else {
        wait(NULL);
        printf("Child Complete\n");
    }
    return 0;
}
// #endregion
