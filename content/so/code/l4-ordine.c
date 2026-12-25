// #region solutie
#include <stdio.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void) {
    pid_t pid = fork();
    if (pid < 0) { perror("fork"); return 1; }
    if (pid == 0) {
        printf("First!\n");
        return 0;
    }
    if (wait(NULL) < 0) { perror("wait"); return 1; }
    printf("Last!\n");                            // copilul s-a terminat sigur
    return 0;
}
// #endregion
