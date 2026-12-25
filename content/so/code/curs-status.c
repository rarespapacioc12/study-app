// #region solutie
#define _GNU_SOURCE
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/wait.h>
#include <unistd.h>

int main(int argc, char *argv[]) {
    if (argc != 3 || (strcmp(argv[1], "cod") && strcmp(argv[1], "semnal"))) {
        fprintf(stderr, "utilizare: %s cod|semnal numar\n", argv[0]);
        return 1;
    }
    int k = atoi(argv[2]);
    pid_t pid = fork();
    if (pid < 0) { perror("fork"); return 1; }
    if (pid == 0) {
        if (!strcmp(argv[1], "cod")) exit(k);
        if (kill(getpid(), k) < 0) perror("kill");
        exit(100);                                // semnal ignorat sau număr greșit
    }
    int status;
    pid_t gata = wait(&status);
    if (gata < 0) { perror("wait"); return 1; }
    if (WIFEXITED(status)) printf("copilul s-a terminat cu codul %d\n", WEXITSTATUS(status));
    else if (WIFSIGNALED(status)) printf("copilul a fost oprit de semnalul %d (%s)\n", WTERMSIG(status), strsignal(WTERMSIG(status)));
    return gata == pid ? 0 : 1;
}
// #endregion
