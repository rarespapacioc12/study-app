// #region solutie
#include <errno.h>
#include <fcntl.h>
#include <stdio.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void) {
    char nume[64];
    size_t dim = getpagesize();
    snprintf(nume, sizeof nume, "/eliberare_%d", getpid());
    int fd = shm_open(nume, O_CREAT | O_EXCL | O_RDWR, S_IRUSR | S_IWUSR);
    if (fd < 0) { perror("shm_open"); return 1; }
    if (ftruncate(fd, dim) < 0) { perror("ftruncate"); shm_unlink(nume); return 1; }
    char *p = mmap(NULL, dim, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
    if (p == MAP_FAILED) { perror("mmap"); shm_unlink(nume); return 1; }

    close(fd);                                    // maparea rămâne valabilă
    if (shm_unlink(nume) < 0) { perror("shm_unlink"); return 1; }
    if (shm_open(nume, O_RDWR, 0) < 0) printf("dupa shm_unlink, numele: %s\n", strerror(errno));

    pid_t pid = fork();
    if (pid < 0) { perror("fork"); return 1; }
    if (pid == 0) { strcpy(p, "scris de copil"); _exit(0); }
    if (wait(NULL) < 0) { perror("wait"); return 1; }
    printf("prin mapare: %s\n", p);

    if (munmap(p, dim) < 0) { perror("munmap"); return 1; }   // acum se eliberează memoria
    printf("eliberat\n");
    return 0;
}
// #endregion
