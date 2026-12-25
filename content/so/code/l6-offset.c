// #region solutie
#include <errno.h>
#include <fcntl.h>
#include <stdio.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <unistd.h>

int fd;

void incearca(size_t len, off_t offset) {
    void *p = mmap(NULL, len, PROT_READ | PROT_WRITE, MAP_SHARED, fd, offset);
    if (p == MAP_FAILED) { printf("len %zu, offset %ld: %s\n", len, (long)offset, strerror(errno)); return; }
    printf("len %zu, offset %ld: ok\n", len, (long)offset);
    munmap(p, len);
}

int main(void) {
    char nume[64];
    long pagina = getpagesize();
    snprintf(nume, sizeof nume, "/offset_%d", getpid());
    fd = shm_open(nume, O_CREAT | O_EXCL | O_RDWR, S_IRUSR | S_IWUSR);
    if (fd < 0) { perror("shm_open"); return 1; }
    shm_unlink(nume);                             // numele nu mai e necesar, avem descriptorul
    if (ftruncate(fd, 2 * pagina) < 0) { perror("ftruncate"); return 1; }

    incearca(100, 500);                           // exemplul din laborator
    incearca(100, 0);
    incearca(100, pagina);

    // Octeții 500..599: încărcăm de la începutul paginii și ne deplasăm în pointer.
    char *baza = mmap(NULL, 600, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
    if (baza == MAP_FAILED) { perror("mmap"); return 1; }
    strcpy(baza + 500, "salut");
    char buf[6] = "";
    if (pread(fd, buf, 5, 500) != 5) { perror("pread"); return 1; }
    printf("la octetul 500: %s\n", buf);
    munmap(baza, 600);                            // cu adresa întoarsă de mmap, nu baza + 500
    close(fd);
    return 0;
}
// #endregion
