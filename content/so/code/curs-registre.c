// #region solutie
#include <stdio.h>
#include <sys/mman.h>
#include <sys/syscall.h>

// Apel de sistem direct pe Linux x86-64: numărul în rax, parametrii în rdi, rsi, rdx, r10, r8, r9.
static long apel(long nr, long a, long b, long c, long d, long e, long f)
{
    long rez;
    register long r10 __asm__("r10") = d;
    register long r8 __asm__("r8") = e;
    register long r9 __asm__("r9") = f;
    __asm__ volatile("syscall" : "=a"(rez)
                     : "a"(nr), "D"(a), "S"(b), "d"(c), "r"(r10), "r"(r8), "r"(r9)
                     : "rcx", "r11", "memory");
    return rez;                           // aici eroarea este -cod; libc o mută în errno
}

int main(void)
{
    // șase parametri, toți în registre
    long adr = apel(SYS_mmap, 0, 4096, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
    if (adr < 0 && adr > -4096) { fprintf(stderr, "mmap: eroarea %ld\n", -adr); return 1; }
    char *p = (char *)adr;
    int n = snprintf(p, 4096, "salut din registre\n");
    if (apel(SYS_write, 1, adr, n, 0, 0, 0) != n) return 1;
    printf("write pe descriptorul 99: %ld\n", apel(SYS_write, 99, adr, n, 0, 0, 0));
    return apel(SYS_munmap, adr, 4096, 0, 0, 0, 0) != 0;
}
// #endregion
