// #region solutie
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/wait.h>
#include <unistd.h>

int main(int argc, char *argv[]) {
    int n = argc == 3 ? atoi(argv[2]) : 0;
    if (n < 1 || (strcmp(argv[1], "evantai") && strcmp(argv[1], "lant"))) {
        fprintf(stderr, "utilizare: %s evantai|lant n\n", argv[0]);
        return 1;
    }
    int lant = !strcmp(argv[1], "lant");
    for (int i = 0; i < n; i++) {
        pid_t pid = fork();
        if (pid < 0) { perror("fork"); break; }
        if (lant && pid > 0) break;               // părintele se oprește, copilul continuă
        if (!lant && pid == 0) break;             // copilul se oprește, părintele continuă
    }
    while (wait(NULL) > 0) ;                      // așteaptă înainte să afișeze
    printf("%d are parintele %d\n", getpid(), getppid());
    return 0;
}
// #endregion
