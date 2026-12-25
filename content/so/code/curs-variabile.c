// #region solutie
#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <unistd.h>

int global = 5;

int main(void) {
    int local = 5, *heap = malloc(sizeof(int));
    if (heap == NULL) { perror("malloc"); return 1; }
    *heap = 5;
    pid_t pid = fork();
    if (pid < 0) { perror("fork"); return 1; }
    if (pid == 0) {
        global += 15; local += 15; *heap += 15;   // modifică doar copia copilului
        printf("copil:   %d %d %d adresa %p\n", global, local, *heap, (void *)&global);
    } else {
        if (wait(NULL) < 0) { perror("wait"); return 1; }
        printf("parinte: %d %d %d adresa %p\n", global, local, *heap, (void *)&global);
    }
    free(heap);
    return 0;
}
// #endregion
