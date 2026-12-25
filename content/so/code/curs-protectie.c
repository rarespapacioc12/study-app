// #region solutie
#define _GNU_SOURCE
#include <signal.h>
#include <stdio.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void) {
    size_t pag = (size_t)getpagesize();
    int stare;
    char *p = mmap(NULL, pag, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
    if (p == MAP_FAILED) { perror("mmap"); return 1; }
    strcpy(p, "date");
    if (mprotect(p, pag, PROT_READ)) { perror("mprotect"); return 1; }   // pagina devine read-only
    printf("citire: %s\n", p);
    fflush(stdout);
    pid_t pid = fork();
    if (pid < 0) { perror("fork"); return 1; }
    if (pid == 0) { *(volatile char *)p = 'X'; _exit(0); }   // scrierea încalcă protecția
    if (waitpid(pid, &stare, 0) < 0) { perror("waitpid"); return 1; }
    if (WIFSIGNALED(stare) && WTERMSIG(stare) == SIGSEGV) printf("scriere: SIGSEGV\n");
    else printf("scriere: permisă\n");
    if (munmap(p, pag)) { perror("munmap"); return 1; }
    return 0;
}
// #endregion
