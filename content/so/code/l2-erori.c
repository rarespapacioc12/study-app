// #region solutie
#include <errno.h>
#include <fcntl.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>

// `esuat` spune dacă apelul a semnalat eroare; doar atunci errno are sens.
static void arata(const char *apel, int esuat)
{
    int e = errno;
    if (esuat) printf("%s: errno = %d (%s)\n", apel, e, strerror(e));
    else printf("%s: a reusit\n", apel);
}

int main(void)
{
    char c = 'x';
    int p[2];
    void *volatile gresit = (void *)1;    // nu e o adresă a programului

    if (pipe(p) < 0) { perror("pipe"); return 1; }
    arata("open fisier inexistent", open("nu/exista", O_RDONLY) < 0);
    arata("read descriptor -1", read(-1, &c, 1) < 0);
    arata("write adresa 1", write(p[1], gresit, 1) < 0);
    arata("lseek whence 99", lseek(p[0], 0, 99) < 0);
    arata("mmap imens", mmap(NULL, SIZE_MAX / 2, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0) == MAP_FAILED);
    arata("write corect", write(p[1], &c, 1) < 0);
    close(p[0]);
    close(p[1]);
    return 0;
}
// #endregion
