// #region solutie
#include <errno.h>
#include <fcntl.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <sys/wait.h>
#include <unistd.h>

unsigned long long citeste(const char *s) {       // 0 = argument greșit
    char *rest;
    if (*s < '0' || *s > '9') return 0;
    errno = 0;
    unsigned long long n = strtoull(s, &rest, 10);
    return errno || *rest ? 0 : n;
}

// Scrie șirul în zona de `max` octeți; întoarce 1 dacă nu încape sau depășește tipul.
int collatz(unsigned long long n, char *zona, size_t max) {
    size_t p = snprintf(zona, max, "%llu: %llu", n, n);
    while (n != 1 && p < max) {
        if (n % 2 == 0) n /= 2;
        else if (n > (ULLONG_MAX - 1) / 3) return 1;
        else n = 3 * n + 1;
        p += snprintf(zona + p, max - p, " %llu", n);
    }
    if (p < max) p += snprintf(zona + p, max - p, ".\n");
    return p >= max;                              // snprintf nu scrie niciodată peste max
}

int main(int argc, char *argv[]) {
    if (argc < 2) { fprintf(stderr, "utilizare: %s n1 [n2 ...]\n", argv[0]); return 1; }
    for (int i = 1; i < argc; i++)
        if (citeste(argv[i]) == 0) { fprintf(stderr, "numar gresit: %s\n", argv[i]); return 1; }

    size_t zona = 4 * getpagesize(), total = zona * (argc - 1);   // zona: multiplu de pagină
    char nume[64];
    snprintf(nume, sizeof nume, "/collatz_%d", getpid());
    int fd = shm_open(nume, O_CREAT | O_EXCL | O_RDWR, S_IRUSR | S_IWUSR);
    if (fd < 0) { perror("shm_open"); return 1; }
    if (ftruncate(fd, total) < 0) { perror("ftruncate"); shm_unlink(nume); return 1; }

    printf("Starting parent %d\n", getpid());
    fflush(stdout);
    int rau = 0;
    for (int i = 1; i < argc; i++) {
        pid_t pid = fork();
        if (pid < 0) { perror("fork"); rau = 1; break; }
        if (pid == 0) {                           // copilul încarcă doar zona lui
            char *p = mmap(NULL, zona, PROT_READ | PROT_WRITE, MAP_SHARED, fd, (i - 1) * zona);
            if (p == MAP_FAILED) { perror("mmap"); return 1; }
            int r = collatz(citeste(argv[i]), p, zona);
            if (r) fprintf(stderr, "%s: sirul nu incape\n", argv[i]);
            if (munmap(p, zona) < 0) { perror("munmap"); r = 1; }
            close(fd);
            printf("Done Parent %d Me %d\n", getppid(), getpid());
            return r;
        }
    }
    int status;
    while (wait(&status) > 0)
        if (!WIFEXITED(status) || WEXITSTATUS(status) != 0) rau = 1;

    char *p = mmap(NULL, total, PROT_READ, MAP_SHARED, fd, 0);    // părintele vede tot obiectul
    if (p == MAP_FAILED) { perror("mmap"); shm_unlink(nume); return 1; }
    if (!rau) for (int i = 0; i < argc - 1; i++) printf("%s", p + i * zona);

    if (munmap(p, total) < 0) { perror("munmap"); rau = 1; }
    close(fd);
    if (shm_unlink(nume) < 0) { perror("shm_unlink"); rau = 1; }
    printf("Done Parent %d Me %d\n", getppid(), getpid());
    return rau;
}
// #endregion
