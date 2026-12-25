// #region solutie
#include <stdio.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void) {
    printf("Salut\n");
    printf("A");
    if (fork() < 0) { perror("fork"); return 1; }
    printf("B\n");
    while (wait(NULL) > 0) ;
    return 0;
}
// #endregion
