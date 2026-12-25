// #region solutie
#define _GNU_SOURCE
#include <errno.h>
#include <stdio.h>
#include <string.h>
#include <sys/syscall.h>
#include <unistd.h>

int main(void)
{
    // SYS_write este 4 pe OpenBSD și 1 pe Linux x86-64: folosim numele, nu numărul
    if (syscall(SYS_write, STDOUT_FILENO, "Hello!", 6) != 6) { perror("syscall write"); return 1; }

    // același rezultat ca getpid(), fără funcția din bibliotecă
    printf("\nacelasi pid: %s\n", syscall(SYS_getpid) == getpid() ? "da" : "nu");

    // un număr care nu este în tabelă
    if (syscall(100000) == -1) printf("apelul 100000: %s\n", strerror(errno));
    return 0;
}
// #endregion
