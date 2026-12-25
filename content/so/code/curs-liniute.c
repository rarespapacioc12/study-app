// #region solutie
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/wait.h>
#include <unistd.h>

int main(int argc, char *argv[]) {
    int n = argc >= 2 ? atoi(argv[1]) : 2;
    int goleste = argc == 3 && !strcmp(argv[2], "flush");
    if (n < 0 || n > 8) { fprintf(stderr, "n intre 0 si 8\n"); return 1; }
    for (int i = 0; i < n; i++) {
        if (fork() < 0) { perror("fork"); return 1; }
        printf("-");
        if (goleste) fflush(stdout);
    }
    while (wait(NULL) > 0) ;
    return 0;
}
// #endregion
