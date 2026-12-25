// #region solutie
#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <sys/mman.h>
#include <sys/wait.h>
#include <unistd.h>

static int *pagina(int tip) {
    int *p = mmap(NULL, (size_t)getpagesize(), PROT_READ | PROT_WRITE, tip | MAP_ANONYMOUS, -1, 0);
    if (p == MAP_FAILED) { perror("mmap"); exit(1); }
    return p;
}

int main(void) {
    int *comun = pagina(MAP_SHARED), *privat = pagina(MAP_PRIVATE), stare;
    *comun = *privat = 1;
    pid_t pid = fork();
    if (pid < 0) { perror("fork"); return 1; }
    if (pid == 0) { *comun = 2; *privat = 2; _exit(0); }     // aceleași adrese logice ca în părinte
    if (waitpid(pid, &stare, 0) < 0) { perror("waitpid"); return 1; }
    printf("comun = %d, privat = %d\n", *comun, *privat);
    if (munmap(comun, (size_t)getpagesize()) || munmap(privat, (size_t)getpagesize())) { perror("munmap"); return 1; }
    return 0;
}
// #endregion
